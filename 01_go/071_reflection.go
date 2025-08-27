// go: use reflect to inspect type and kind, get and set values, access struct fields and tags

package main

import (
	"fmt"
	"reflect"
)

type User struct {
	ID    int    `json:"id"`
	Name  string `json:"name"`
	Admin bool   `json:"admin"`
}

func main() {
	// Introspection
	var x float64 = 3.4
	v := reflect.ValueOf(x)
	t := reflect.TypeOf(x)

	fmt.Println("Type:", t)            // float64
	fmt.Println("Kind:", t.Kind())     // float64
	fmt.Println("Value:", v.Float())   // 3.4
	fmt.Println("CanSet:", v.CanSet()) // false

	// Setting values requires a pointer
	vp := reflect.ValueOf(&x).Elem()
	fmt.Println("CanSet pointer Elem:", vp.CanSet()) // true
	vp.SetFloat(7.1)
	fmt.Println("Updated value:", x)

	// Struct fields and tags
	u := User{ID: 10, Name: "Alice", Admin: true}
	ut := reflect.TypeOf(u)
	uv := reflect.ValueOf(u)

	for i := 0; i < ut.NumField(); i++ {
		field := ut.Field(i)
		val := uv.Field(i).Interface()
		fmt.Printf("%s (%s) = %v, tag=%q\n",
			field.Name, field.Type, val, field.Tag.Get("json"))
	}

	// Dynamic call
	add := func(a, b int) int { return a + b }
	fn := reflect.ValueOf(add)
	args := []reflect.Value{reflect.ValueOf(2), reflect.ValueOf(3)}
	result := fn.Call(args)
	fmt.Println("Call result:", result[0].Int())
}
