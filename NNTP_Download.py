import nntplib
import socket
host='your.nntp.server'
grnm='comp.lang.python'
user='wesley'
pas='youllNeverGuess'
def main():
    try:
        n=nntplib.NNTP(host)
        #, (user=user, password=pas)
    except socket.gaierror as e:
        print('Error: can not reach host "%s"' % host)
        print('("%s")' % eval(str(e))[1])
        return
    except nntplib.NNTPPermanentError as e:
        print('Error: access denied on "%s"' % host)
        print('("%s")' % str(e))    
        return
    print('***Connected to host "%s"' % host)
    try:
        rsp,ct,fst,lst,grp=n.group(grnm)
    except nntplib.NNTPTemporaryError as ee:
        print('Error: can not load group "%s"' % grnm)
        print('("%s")' % str(e))
        print('server may require authentcation')
        print('Uncomment/edit login line above')
        n.quit()
        return
    except nntplib.NNTPTemporaryError as ee:
        print('ERROR: group "%s" unavailable' % grnm)
        print('("%s")' % str(e))
        n.quit()
        return
    print('*** Found newsgroup "%s"'% grnm)
    rng ='%s-%s' %(lst,lst)
    rsp,frm= n.xhdr('from',rng)
    rsp, sub = n.xhdr('subject', rng)
    rsp, dat = n.xhdr('date', rng)
    print('''*** Found last articie (#%s)：
    From:%s
    Subject:%s
    Date:%s''' % (lst, frm[0][1], sub[0][1], dat[0][1]))
    rsp, anum, mid, data = n.body(lst)
    displayFirst20(data)
    n.quit()
def displayFirst20(data):
    print('*** First (<= 20) meaningful lines:\n')
    count=0
    lines =(line.rstrip() for line in data)
    lastBlank = True
    for line in lines:
        if line:
            lower = line.lower()
            if (lower.startswith('>')and not\
                lower.startswith('>>>')) or \
                lower.startswith('|')or \
                lower.startswith('in article') or \
                lower.endswith('writes:') or \
                lower.endswith('wrote:'):
                    continue
        if not lastBlank or (lastBlank and line):
            print('%s' % line)
            if line:
                count+=1
                lastBlank = False
            else:    
                lastBlank = True
        if count ==20:
            break    
if __name__=='__main__':
    main()        