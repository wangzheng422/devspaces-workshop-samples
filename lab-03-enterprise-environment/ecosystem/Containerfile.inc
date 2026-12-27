USER 0
COPY --chmod=0444 extensions.lock.json fetch.py check.py /opt/order-catalog/
RUN python3 /opt/order-catalog/fetch.py /opt/order-vsix && chmod -R a+rX /opt/order-vsix
COPY --chmod=0644 package.json package-lock.json order.py order.js eslint.config.mjs .prettierrc.json /opt/order-practice/
RUN cd /opt/order-practice && npm ci --ignore-scripts --no-fund --no-audit --registry=https://registry.npmjs.org/ && chmod -R a+rX /opt/order-practice
USER 1001
