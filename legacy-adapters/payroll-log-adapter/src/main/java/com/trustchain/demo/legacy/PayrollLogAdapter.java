package com.trustchain.demo.legacy;

import org.apache.logging.log4j.LogManager;
import org.apache.logging.log4j.Logger;

public class PayrollLogAdapter {
    private static final Logger logger = LogManager.getLogger(PayrollLogAdapter.class);

    public void archive(String payrollBatchId) {
        logger.info("Archiving payroll batch {}", payrollBatchId);
    }
}
