<?xml version="1.0" ?>
<xsl:stylesheet xmlns:xsl="http://www.w3.org/1999/XSL/Transform" version="1.0">
  <xsl:output method="html" indent="yes"/>
  <xsl:template match="/">
    <xsl:apply-templates select="catalog"/>
  </xsl:template>
  <xsl:template match="author">
    <div class="author">
      <strong>author: </strong>
      <xsl:apply-templates/>
    </div>
  </xsl:template>
  <xsl:template match="book">
    <div class="book">
      <strong>book: </strong>
      <xsl:apply-templates/>
    </div>
  </xsl:template>
  <xsl:template match="catalog">
    <div class="catalog">
      <strong>catalog: </strong>
      <xsl:apply-templates/>
    </div>
  </xsl:template>
  <xsl:template match="description">
    <div class="description">
      <strong>description: </strong>
      <xsl:apply-templates/>
    </div>
  </xsl:template>
  <xsl:template match="genre">
    <div class="genre">
      <strong>genre: </strong>
      <xsl:apply-templates/>
    </div>
  </xsl:template>
  <xsl:template match="price">
    <div class="price">
      <strong>price: </strong>
      <xsl:apply-templates/>
    </div>
  </xsl:template>
  <xsl:template match="publish_date">
    <div class="publish_date">
      <strong>publish_date: </strong>
      <xsl:apply-templates/>
    </div>
  </xsl:template>
  <xsl:template match="title">
    <div class="title">
      <strong>title: </strong>
      <xsl:apply-templates/>
    </div>
  </xsl:template>
</xsl:stylesheet>
