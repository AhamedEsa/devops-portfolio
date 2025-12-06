package main

import (
	"fmt"
	"net"
	"sync"
	"time"
)

func scanPort(port int, wg *sync.WaitGroup) {
	defer wg.Done()
	address := fmt.Sprintf("localhost:%d", port)
	conn, err := net.DialTimeout("tcp", address, 500*time.Millisecond)
	if err != nil {
		return
	}
	conn.Close()
	fmt.Printf(" [!] Port %d is OPEN\n", port)
}

func main() {
	var wg sync.WaitGroup
	fmt.Println("Starting Port Scan on localhost...")
    start := time.Now()

	// Scan first 1024 ports
	for i := 1; i <= 1024; i++ {
		wg.Add(1)
		go scanPort(i, &wg) 
	}

	wg.Wait()
    elapsed := time.Since(start)
	fmt.Printf("Scan complete in %s\n", elapsed)
}