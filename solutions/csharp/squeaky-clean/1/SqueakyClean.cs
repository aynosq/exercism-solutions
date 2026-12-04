using System;
using System.Text;

public static class Identifier
{
    public static string Clean(string identifier)
    {
        StringBuilder result = new StringBuilder();
        bool afterDash = false;

        foreach (char c in identifier)
        {
            if (c == ' ')
            {
                result.Append('_');
            }
            else if (char.IsControl(c))
            {
                result.Append("CTRL");
            }
            else if (c == '-')
            {
                afterDash = true;
            }
            else if (char.IsLetter(c) && (c < 'α' || c > 'ω'))
            {
                if (afterDash)
                {
                    result.Append(char.ToUpperInvariant(c));
                    afterDash = false;
                }
                else
                {
                    result.Append(c);
                }
            }
        }

        return result.ToString();
    }
}