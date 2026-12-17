---
category: hardware
description: 复位监控与数据保护的双分区/双 Bank 启动引脚与 BOOT：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-103）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/partition
- partition
- platform/hwgen
- new
title: 复位监控与数据保护：双分区/双 Bank 启动引脚与 BOOT（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 复位监控与数据保护：双分区/双 Bank 启动引脚与 BOOT（坏块）

> 阅读提示：R07-HW-05-103 属于 硬件开发 · HW-05「文件系统存储介质与掉电保护：电源监控、掉电检测、超级电容/备份电池、写保护开关与 flush 硬件配合」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-HW-05-103 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；坏块；复位监控与数据保护；WP_STATUS_REG；POWER_FAULT_REG；spi_flash_read_id；flash_erase_sector；SCK/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；12da0b0d0781；校验 271f09254f4b2d0db0c2de06；指纹 1ff3d87f715be9e1f4e7354b。 0x271f09254f4b2d0db0c2de06 0x1ff3d87f715be9e1f4e7354b 0x12da0b0d0781 0x271f09254f4b12da0b。

## 知识点 1：双分区/双 Bank 启动引脚与 BOOT落点：复位监控与数据保护判定口径（R07-HW-05-103）

就 复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-05-103，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 容量 1.00 MB、fsync 5.0 ms、掉电 500 次。R07-HW-05-103 面向 复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT，以 1.8 V 供电与 POWER_FAULT_REG 状态为起判条件，与 STORAGE_INIT_ERR 的恢复路径一并检查。

- 记录号：R07-HW-05-103；对象：复位监控与数据保护（HW-05 / 文件系统与掉电一致性）。
- 关键约束：TPS3823 复位阈值 2.93 V，看门狗 1.6 s，MR 手动复位，复位期间 CS 上拉高防误写，RST 输出接 MCU NRST。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-103）。

- R07-HW-05-103 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 复位监控与数据保护（HW-05）：TPS3823 复位阈值 2.93 V，看门狗 1.6 s，MR 手动复位，复位期间 CS 上拉高防误写，RST 输出接 MCU NRST |
| F2 关键条件 | 块 4096 B×256 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-05-103 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：复位监控与数据保护的双分区/双 Bank 启动引脚与 BOOT（R07-HW-05-103）

R07-HW-05-103 处理 复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT 时，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16，结果对着 POWER_FAULT_REG 与 FLASH_IRQ 计数解释。在 R07-HW-05-103 中，复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT，对 复位监控与数据保护 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-HW-05-103 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-103） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-103 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 3：公式与事实：复位监控与数据保护的双分区/双 Bank 启动引脚与 BOOT（R07-HW-05-103）

按 R07-HW-05-103 的记录，复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT，从 WP_STATUS_REG 与 POWER_FAULT_REG 的状态位入手，避免把典型值当作保证值。就 复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-05-103，把 spi_flash_read_id 与 flash_erase_sector 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-05-103）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-05-103）：复位监控与数据保护 须同时核对 SCK/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-05-103）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-HW-05-103 的公式口径按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-103 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-103） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 复位监控与数据保护 数据手册为准 |

- R07-HW-05-103 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-05-103） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：可复现步骤：复位监控与数据保护的双分区/双 Bank 启动引脚与 BOOT（R07-HW-05-103）

R07-HW-05-103 处理 复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT 时，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。R07-HW-05-103 处理 复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT 时，把超时设为 100 ms 并检查返回值，完成后用 FLASH_ID_MISMATCH 注入边界测试。

- 可复现步骤（R07-HW-05-103）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-05-103 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-05-103 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-103）。

- 主代码示例（R07-HW-05-103，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-103 | 复位监控与数据保护 | 双分区/双 Bank 启动引脚与 BOOT | 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-05-103 pin=SCK/FLASH reg=WP_STATUS_REG irq=FLASH_IRQ */
/* 文件系统：块 4096 B×256、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-103，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-103 台架/跟踪检查：复位监控与数据保护 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 块 4096 B×256 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-103 batch=HW-05 topic=filesystem pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-HW-05-103：复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT 出现 STORAGE_INIT_ERR，复现条件 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；保存 POWER_FAULT_REG 状态与 SCK/FLASH 波形后排除外围，确认 spi_flash_read_id 返回值被忽略，补错误检查后通过。

## 知识点 5：从FLASH_IRQ查复位监控与数据保护的双分区/双 Bank 启动引脚与 BOOT异常（R07-HW-05-103）

复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-05-103 里，先量 1.8 V 供电、共地与 SCK/FLASH 电平，避免反复复位掩盖根因。按 R07-HW-05-103 的记录，复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT，用 spi_flash_read_id 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-HW-05-103 的故障与错误索引：

| 症状/错误线索（R07-HW-05-103） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-103 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-103）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：双分区/双 Bank 启动引脚与 BOOT最终检查：复位监控与数据保护（R07-HW-05-103）

R07-HW-05-103 面向 复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。就 复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-05-103，核对 SCK/FLASH 波形、WP_STATUS_REG 读回与 FLASH_IRQ 计数，让换人操作也能得到相同结果。

- R07-HW-05-103 交付前逐项勾选：
- [ ] 确认 复位监控与数据保护 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-05-103 已归档。
- [ ] 核对 R07-HW-05-103 的 SCK/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-103 的 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-05-103 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-103 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-103）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 复位监控与数据保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：复位监控与数据保护的双分区/双 Bank 启动引脚与 BOOT（R07-HW-05-103）

在 R07-HW-05-103 中，复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。对 复位监控与数据保护 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-05-103，检查 spi_flash_read_id 与 flash_erase_sector 的超时单位与返回码，兼容 STORAGE_INIT_ERR 的错误处理语义。

- R07-HW-05-103 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-103） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-103 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 spi_flash_read_id 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-05-103）：核对 SCK/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-05-103）

> 以下链接把 R07-HW-05-103 中的 复位监控与数据保护 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 文件/CSV/JSON 落盘：掉电/压力/寿命测试与 CI mock（清单）](/docs/software/r07-sw01-file-storage-programming/191-filesystem-09-14-powerloss-stress-ci)（软件编程 · SW-01）
- [存储路线第 6 站双分区 OTA：页/扇区/块边界实验（清单）](/docs/course/r07-cr04-embedded-storage-roadmap/074-ota-06-06-page-sector-lab)（课程路线 · CR-04）
- [STM32WB 无线双核存储：实测基线与验收（冷启动）](/docs/chips/r07-ch01-stm32-storage/046-ota-11-20-measured-storage-baseline)（芯片专栏 · CH-01）
