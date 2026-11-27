
describe('Suite name', () => {
  it('veriy title', () => {
    cy.visit('https://example.cypress.io/todo')
    cy.title().should('include', 'Cypress')


  })
  it('test2', function(){
    expect(true).to.equal(true)
  })
  it('test3', () => {
    expect(true).to.equal(true)
  })
})