import json
import re


class BaseOutputter:
    def format(self, lines, docstrings, indent=None):
        raise NotImplementedError()


class StringOutptter(BaseOutputter):

    def format(self, lines, docstrings, indent=None):
        for d in reversed(docstrings):
            col = d['start_col'] + indent
            ret = []
            for line in d['docstring'].split('\n'):
                if line == '':
                    ret.append('')
                else:
                    ret.append('{0}{1}'.format(' ' * col, line))

            lineno = self.detect_insert_point(
                lines,
                d['start_lineno'],
                d['end_lineno'],
            )

            lines.insert(lineno, '\n'.join(ret))

        return '\n'.join(lines)


class JSONOutputter(BaseOutputter):
    def format(self, lines, docstrings, indent=None):
        results = []
        for d in docstrings:
            col = d['start_col'] + indent
            ret = []
            for line in d['docstring'].split('\n'):
                if line == '':
                    ret.append('')
                else:
                    ret.append('{0}{1}'.format(' ' * col, line))

            results.append({
                'docstring': '\n'.join(ret),
                'start_col': col,
                'start_lineno': d['start_lineno'],
                'end_col': d['end_col'],
                'end_lineno': d['end_lineno'],
            })

        return json.dumps(results)
