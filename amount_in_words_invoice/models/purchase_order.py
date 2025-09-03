# -*- coding: utf-8 -*-
###################################################################################
#
#    Cybrosys Technologies Pvt. Ltd.
#
#    Copyright (C) 2023-TODAY Cybrosys Technologies (<https://www.cybrosys.com>).
#    Author: Cybrosys Technologies (<https://www.cybrosys.com>)
#
#    This program is free software: you can modify
#    it under the terms of the GNU Affero General Public License (AGPL v3) as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
###################################################################################
from odoo import fields, models


class PurchaseOrder(models.Model):
    """
        Inherit the Purchase Order model to add amount in words in purchase order.

        Methods:
            _compute_number_to_words(self):
                Function to Change the purchase order total amount to words.
    """
    _inherit = 'purchase.order'

    number_to_words = fields.Char(string="Amount in Words (Total) : ",
                                  compute='_compute_number_to_words',
                                  help="To showing total amount in words")

    #def _compute_number_to_words(self):
     #   """Compute the amount to words in Purchase Order"""
      #  for rec in self:
       #     rec.number_to_words = rec.currency_id.amount_to_text(
        #        rec.amount_total)

   # def _compute_number_to_words(self):
    #    """Compute amount in words with exactly one 'And' before cents and proper cents formatting"""
     #   for rec in self:
      #      if rec.currency_id and rec.amount_total:
       #         # Get standard amount in words
        #        words = rec.currency_id.amount_to_text(rec.amount_total)

                # First remove all 'And's (case insensitive)
              #  clean_words = words.replace(' And ', ' ').replace(' and ', ' ')

                # Handle both plural and singular dollar cases
               # if 'Dollars' in clean_words:
                 #   parts = clean_words.split('Dollars', 1)
                  #  dollar_part = parts[0].strip()
                   # cent_part = parts[1].strip() if len(parts) > 1 else ''

                    # Process cents part - convert numbers to words if needed
                    #if cent_part and cent_part.isdigit():
                     #   cents_num = int(cent_part)
                      #  if cents_num > 0:
                       #     cent_words = rec.currency_id.amount_to_text(cents_num).lower()
                        #    # Remove any 'dollars' part that might be in cents conversion
                         #   cent_words = cent_words.replace('dollars', '').strip()
                          #  cent_part = f"{cent_words} Cents"
                       # else:
                        #    cent_part = ''

                    # Reconstruct with single 'And' before cents if cents exist
                    #if cent_part:
                     #   words = f"{dollar_part} Dollars And {cent_part}"
                   # else:
                     #   words = f"{dollar_part} Dollars"

                #elif 'Dollar' in clean_words:  # Handle singular case
                   # parts = clean_words.split('Dollar', 1)
                   # dollar_part = parts[0].strip()
                    #cent_part = parts[1].strip() if len(parts) > 1 else ''

                   # if cent_part and cent_part.isdigit():
                        #cents_num = int(cent_part)
                        #if cents_num > 0:
                            #cent_words = rec.currency_id.amount_to_text(cents_num).lower()
                            #cent_words = cent_words.replace('dollars', '').strip()
                           # cent_part = f"{cent_words} Cents"
                        #else:
                          #  cent_part = ''

                   # if cent_part:
                       # words = f"{dollar_part} Dollar And {cent_part}"
                  #  else:
                        #words = f"{dollar_part} Dollar"

                # Capitalize first letter and clean spaces
               # words = words[0].upper() + words[1:].strip()
                #rec.number_to_words = words
            #else:
               # rec.number_to_words = ''
    def _compute_number_to_words(self):
        """Compute amount in words with exactly one 'And' before cents and proper two-digit cents formatting"""
        for rec in self:
            if rec.currency_id and rec.amount_total:
                # Get the integer and decimal parts
                amount_total = rec.amount_total
                dollars = int(amount_total)
                cents = round((amount_total - dollars) * 100)

                # Convert dollars to words
                dollar_words = rec.currency_id.amount_to_text(dollars)

                # Remove any existing 'And' from dollar part
                dollar_words = dollar_words.replace(' And ', ' ').replace(' and ', ' ').strip()

                # Remove currency name from dollar words to avoid duplication
                dollar_words = dollar_words.replace('dollars', '').replace('Dollars', '').strip()

                # Handle dollar/dollars pluralization
                if dollars == 1:
                    dollar_text = "Dollar"
                else:
                    dollar_text = "Dollars"

                # Handle cents part
                if cents > 0:
                    # Ensure cents are exactly two digits (pad with zero if needed)
                    cents_str = f"{cents:02d}"
                    # Convert cents to words (0-99)
                    if cents < 10:
                        cent_words = rec.currency_id.amount_to_text(cents).replace('dollars', '').replace('Dollars',
                                                                                                          '').strip()
                    else:
                        cent_words = rec.currency_id.amount_to_text(cents).replace('dollars', '').replace('Dollars',
                                                                                                          '').strip()

                    # Use singular or plural for cents
                    if cents == 1:
                        cent_text = "Cent"
                    else:
                        cent_text = "Cents"

                    words = f"{dollar_words} {dollar_text} And {cent_words} {cent_text}"
                else:
                    words = f"{dollar_words} {dollar_text}"

                # Capitalize first letter
                words = words[0].upper() + words[1:]
                rec.number_to_words = words
            else:
                rec.number_to_words = ''

    #def _compute_number_to_words(self):
     #   """Compute amount in words with exactly one 'And' before cents and proper two-digit cents formatting"""
      #  for rec in self:
       #     if rec.currency_id and rec.amount_total:
        #        # Get the integer and decimal parts
         #       amount_total = rec.amount_total
          #      dollars = int(amount_total)
           #     cents = round((amount_total - dollars) * 100)

                # Convert dollars to words
                #dollar_words = rec.currency_id.amount_to_text(dollars)

                # Remove any existing 'And' from dollar part
               # dollar_words = dollar_words.replace(' And ', ' ').replace(' and ', ' ').strip()

                # Handle dollar/dollars pluralization
                #if dollars == 1:
                 #   dollar_text = "Dollar"
               # else:
                #    dollar_text = "Dollars"

                # Handle cents part
               # if cents > 0:
                #    # Ensure cents are exactly two digits (pad with zero if needed)
                 #   cents_str = f"{cents:02d}"
                  #  # Convert cents to words (0-99)
                   # if cents < 10:
                    #    cent_words = rec.currency_id.amount_to_text(cents).replace('dollars', '').replace('Dollars',
                                                                                                          #'').strip()
                   # else:
                    #    cent_words = rec.currency_id.amount_to_text(cents).replace('dollars', '').replace('Dollars',
                                                                                                        #  '').strip()

                    # Use singular or plural for cents
                   ## if cents == 1:
                       # cent_text = "Cent"
                   # else:
                       # cent_text = "Cents"

                    #words = f"{dollar_words} {dollar_text} And {cent_words} {cent_text}"
               # else:
                  #  words = f"{dollar_words} {dollar_text}"

                # Capitalize first letter
               # words = words[0].upper() + words[1:]
              #  rec.number_to_words = words
            #else:
             #   rec.number_to_words = ''