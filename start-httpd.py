#!/usr/bin/python

import dispatcher_http as dd

if __name__ == '__main__':
	d = dd.DispatcherHttp(8080)
	d.serve()
