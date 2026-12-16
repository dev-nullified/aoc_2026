#![allow(dead_code)]
#![allow(unused)]
#![allow(unused_variables)]

use std::{env};
use clap::{Parser, value_parser};
use std::fs::File;
use std::io::{BufRead, BufReader};
use std::time::Instant;

mod part1;
mod part2;

struct Cli {
    /// Input file name (positional argument). Default: "input.txt"
    #[arg(default_value = "input.txt")]
    file_name: String,

    /// Optional part flag: 1 or 2. `0` = run both (default)
    #[arg(
        long,
        value_name = "NUMBER",
        value_parser = value_parser!(u8).range(0..=2),
        default_value_t = 0
    )]
    part: u8,
}


fn main() {
    // Parse cli flags
    let args = Cli::parse();

    let filename = &args.file_name; //input file name -- defaults to input.txt
    let run_part = args.part; // Which part of the problem to solve? 0 = all problems (default), 1 = part 1, 2 = part 2


    // Read the input file
    match read_input(filename) {
        // If successful, run parts 1 and 2 and measure their execution time
        Ok(contents) => {

            // Part 1
            if (run_part == 0 || run_part == 1) {
                let start = Instant::now();
                let result1 = part1(&contents);
                println!("Part 1: {}\n        {:?}", result1, start.elapsed());

            }


            // Part 2
            if (run_part == 0 || run_part == 2) {
                let _start = Instant::now();
                let result2 = part2::part2(&contents);
                // println!("\nPart 2: {}\n        {:?}", result2, start.elapsed());
            }

        }

        // If there was an error reading the file, print an error message
        Err(e) => {
            eprintln!("Error reading input {}: {}", filename, e);
        }
    }
}


fn read_input(file: &str) -> Result<Vec<(i64, i64)>, Box<dyn std::error::Error>> {
    let input_file = File::open(file)?;
    let buffered = BufReader::new(input_file);

    let mut data: Vec<(i64, i64)> = Vec::new();

    for line in buffered.lines() {
        let line = line?;

        // Split lines at ',' and append to array
        let temp: Vec<&str> = line.split(',').collect();

        let tuple = (
            temp[1].parse::<i64>().unwrap(),
            temp[0].parse::<i64>().unwrap(),
        );

        data.push(tuple)
    }

    // println!("PARSED INPUT {:?}", data);


    Ok(data)
}