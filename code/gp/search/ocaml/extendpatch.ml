(* Structured crossing-set search for GP(m,kk), m = a^2+b^2, kk = -a/b mod m (OCaml port of multirun.c/fixed.c).
   Crossing set R = {m-1} u [s2, s2+T-1) with s2 = m-T+di+dj*kk; for each (T,di,dj) count end pairs (p,q) for which the
   sigma/tau alternating walk is a single Hamiltonian path (same rules as multirun.c; hits must be re-checked by ftpath.py).
   usage: shiftsearch a b [dTmin dTmax djmax dimax]  *)
let inv x m =
  let rec go t nt r nr = if nr = 0 then ((t mod m) + m) mod m
    else let q = r / nr in go nt (t - q*nt) nr (r - q*nr) in
  go 0 1 m (((x mod m) + m) mod m)

let () =
  let a = int_of_string Sys.argv.(1) and b = int_of_string Sys.argv.(2) in
  let arg i d = if Array.length Sys.argv > i then int_of_string Sys.argv.(i) else d in
  let dtmin = arg 3 (-4) and dtmax = arg 4 8 and djmax = arg 5 6 and dimax = arg 6 4 in
  let split = arg 7 0 = 1 in
  let m = a*a + b*b in
  let kk = (((- a * inv b m) mod m) + m) mod m in
  let r = Bytes.make m '\000' in
  let sg = Array.make m (-2) and ta = Array.make m (-2) in
  let isr x = Bytes.get r x <> '\000' in
  let bl = Array.make m 0 and bh = Array.make m 0 in
  let nb = ref 0 in
  (* pairing along cycle with step st; outer=true records free blocks instead of pairing them *)
  let pairing st pr outer =
    Array.fill pr 0 m (-2); nb := 0;
    let x0 = ref (-1) in
    (try for x = 0 to m-1 do if isr x && not (isr (((x - st) mod m + m) mod m)) then (x0 := x; raise Exit) done with Exit -> ());
    if !x0 < 0 then false else begin
      let ok = ref true and x = ref !x0 and steps = ref 0 in
      while !ok && !steps < m do
        let prevs = ((!x - st) mod m + m) mod m in
        while isr !x do x := (!x + st) mod m; incr steps done;
        let nexts = !x in
        if pr.(prevs) <> -2 || pr.(nexts) <> -2 || prevs = nexts then ok := false
        else begin
          pr.(prevs) <- nexts; pr.(nexts) <- prevs;
          let y = ref ((!x + st) mod m) in incr steps;
          let segstart = !y and len = ref 0 in
          while not (isr !y) do incr len; y := (!y + st) mod m; incr steps done;
          let len = !len - 1 in
          if len < 0 then ok := false
          else if not outer then begin
            if len mod 2 = 1 then ok := false
            else begin let z = ref segstart in
              for _ = 1 to len/2 do let z2 = (!z + st) mod m in pr.(!z) <- z2; pr.(z2) <- !z; z := (z2 + st) mod m done end
          end else if len > 0 then begin bl.(!nb) <- segstart; bh.(!nb) <- len; incr nb end;
          x := !y
        end
      done; !ok end in
  let n = ref 0 in
  let walk p q =
    let x = ref p and steps = ref 1 and res = ref None in
    while !res = None do
      let y = sg.(!x) in incr steps;
      if ta.(y) < 0 then res := Some (y = q && !steps = !n)
      else begin x := ta.(y); incr steps; if !steps > !n + 2 then res := Some false end
    done; !res = Some true in
  let setblock l len e1 e2 =
    let t = ref 0 in
    while !t < len do
      if !t = e1 || !t = e2 then (ta.((l + !t) mod m) <- -1; incr t)
      else begin let u = (l + !t) mod m and v = (l + !t + 1) mod m in ta.(u) <- v; ta.(v) <- u; t := !t + 2 end
    done in
  let solve () =
    let odd = ref [] in
    for i = 0 to !nb - 1 do if bh.(i) mod 2 = 1 then odd := i :: !odd done;
    let cnt = ref 0 in
    (match List.rev !odd with
     | [i0; i1] ->
       for i = 0 to !nb - 1 do if bh.(i) mod 2 = 0 then setblock bl.(i) bh.(i) (-1) (-1) done;
       let e1 = ref 0 in
       while !e1 < bh.(i0) do
         let e2 = ref 0 in
         while !e2 < bh.(i1) do
           setblock bl.(i0) bh.(i0) !e1 (-1); setblock bl.(i1) bh.(i1) !e2 (-1);
           if walk ((bl.(i0) + !e1) mod m) ((bl.(i1) + !e2) mod m) then incr cnt;
           e2 := !e2 + 2 done;
         e1 := !e1 + 2 done
     | [] ->
       for i = 0 to !nb - 1 do setblock bl.(i) bh.(i) (-1) (-1) done;
       for i = 0 to !nb - 1 do
         let e1 = ref 0 in
         while !e1 < bh.(i) do
           let e2 = ref (!e1 + 1) in
           while !e2 < bh.(i) do
             setblock bl.(i) bh.(i) !e1 !e2;
             if walk ((bl.(i) + !e1) mod m) ((bl.(i) + !e2) mod m) then incr cnt;
             e2 := !e2 + 2 done;
           e1 := !e1 + 2 done;
         setblock bl.(i) bh.(i) (-1) (-1)
       done
     | _ -> ());
    !cnt in
  let hits = ref [] in
  (* mode "extra": R = row [m-r0, m) (r0 = odd one of a,b) plus a small pattern placed at every cell c *)
  let r0 = if a mod 2 = 1 then a else b in
  let r0 = r0 in
  (* two patches (vertical domino or 2x2 square) at torus coords (i,j), |i| <= iw, |j| <= jw; coordinates relative to cell 0 *)
  let iw = arg 3 6 and jw = arg 4 (b+2) in
  let shapes = [ ("v", [0;kk]); ("s", [0;1;kk;kk+1]) ] in
  let pos = List.concat_map (fun i -> List.init (2*jw+1) (fun j -> (i, j - jw))) (List.init (2*iw+1) (fun i -> i - iw)) in
  let cell (i,j) = (((i + j*kk) mod m) + m) mod m in
  (* base patch from env BASE="i,j;i,j;..." (vertical dominoes), plus one or two more dominoes in the window *)
  let base = match Sys.getenv_opt "BASE" with None -> [] | Some s ->
    List.map (fun t -> Scanf.sscanf t "%d,%d" (fun i j -> (i,j))) (String.split_on_char ';' s) in
  let pa = Array.of_list pos in
  let np = Array.length pa in
  let dom = [0;kk] in
  let two = Sys.getenv_opt "TWO" <> None in
  for i1 = 0 to np-1 do for i2 = (if two then i1+1 else np-1) to np-1 do
    Bytes.fill r 0 m '\000';
    for j = 1 to r0 do Bytes.set r (m-j) '\001' done;
    let cnt_r = ref r0 and clash = ref false in
    let place c = List.iter (fun o -> let x = (cell c + o) mod m in if isr x then clash := true else (Bytes.set r x '\001'; incr cnt_r)) dom in
    List.iter place base; place pa.(i1); if two then place pa.(i2);
    n := m - !cnt_r;
    if not !clash && !n mod 2 = 0 && 3 * !n >= 2*m - 1 && pairing kk sg false && pairing 1 ta true then begin
      let cnt = solve () in
      if cnt > 0 then begin
        let (x1,y1) = pa.(i1) and (x2,y2) = pa.(i2) in
        hits := (Printf.sprintf "+v(%d,%d)%s" x1 y1 (if two then Printf.sprintf "+v(%d,%d)" x2 y2 else ""), 0, cnt) :: !hits end end
  done done;
  ignore (dtmin, dtmax, djmax, dimax, split);
  Printf.printf "%d %d m=%d kk=%d hits [%s]\n" a b m kk
    (String.concat "; " (List.rev_map (fun (nm,c,k) -> Printf.sprintf "(%s,c=%d,sols=%d)" nm c k) !hits))
