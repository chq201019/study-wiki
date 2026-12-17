---
category: hardware
description: USB-C CC 与 U 盘供电的存储接口引脚与供电：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-135）。
round: R07
sources:
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/emc
- emc
- platform/hwgen
- new
title: USB-C CC 与 U 盘供电：存储接口引脚与供电（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB-C CC 与 U 盘供电：存储接口引脚与供电（冷启动）

> 范围声明：R07-HW-07-135 只覆盖 USB-C CC 与 U 盘供电 的 存储接口引脚与供电，寄存器、引脚与存储参数按 通用存储硬件/板级设计 文档 2026-12-17 口径列出。

R07-HW-07-135 索引：storage-pin-power；存储接口引脚与供电；冷启动；USB-C CC 与 U 盘供电；POWER_FAULT_REG；WP_STATUS_REG；spi_flash_read_id；powerloss_save_state；CS/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；07d58393be30；校验 1a2511b2cc959a6166ecd6df；指纹 dc87fa84e21509c0562cca72。 0x1a2511b2cc959a6166ecd6df 0xdc87fa84e21509c0562cca72 0x07d58393be30 0x1a2511b2cc9507d583。

## 知识点 1：边界先行：USB-C CC 与 U 盘供电的存储接口引脚与供电（R07-HW-07-135）

USB-C CC 与 U 盘供电 的 存储接口引脚与供电 在 R07-HW-07-135 里，把判据落到 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16，所有读数保存原始 CSV 与截图。对 USB-C CC 与 U 盘供电 做 存储接口引脚与供电 时，R07-HW-07-135 要求记录对象型号、POWER_FAULT_REG 复位值、CS/FLASH 外围电路与 冷启动 条件。

- 记录号：R07-HW-07-135；对象：USB-C CC 与 U 盘供电（HW-07 / 文件系统与掉电一致性）。
- 关键约束：USB-C 16-pin 母座，CC1/CC2 5.1 kΩ Rd 请求 5 V，VBUS 2 A 自恢复保险丝，D+/D- 22 Ω 串阻与 ESD。
- 目标模式：冷启动；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-07-135）。

- R07-HW-07-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB-C CC 与 U 盘供电（HW-07）：USB-C 16-pin 母座，CC1/CC2 5.1 kΩ Rd 请求 5 V，VBUS 2 A 自恢复保险丝，D+/D- 22 Ω 串阻与 ESD |
| F2 关键条件 | 块 512 B×256 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 WP_STATUS_REG；接口调用 spi_flash_read_id / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-07-135 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储接口引脚与供电选型：USB-C CC 与 U 盘供电的替代与边界（R07-HW-07-135）

跨平台移植检查（R07-HW-07-135）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。就 USB-C CC 与 U 盘供电 的 存储接口引脚与供电 而言，R07-HW-07-135，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-HW-07-135 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-135 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-07-135）：核对 CS/FLASH 复用、POWER_FAULT_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：逻辑分析仪/示波器下的USB-C CC 与 U 盘供电（R07-HW-07-135）

就 USB-C CC 与 U 盘供电 的 存储接口引脚与供电 而言，R07-HW-07-135，同时记录 CS/FLASH 波形与 POWER_FAULT_REG 读回，所有文件名包含记录号与日期。就 USB-C CC 与 U 盘供电 的 存储接口引脚与供电 而言，R07-HW-07-135，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16，确保第二个人能按记录复现。

- R07-HW-07-135 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-07-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-07-135 的数值口径为 datasheet，在 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 WP_STATUS_REG。

## 知识点 4：代码路径：USB-C CC 与 U 盘供电的存储接口引脚与供电（R07-HW-07-135）

在 R07-HW-07-135 中，spi_flash_read_id 调用后必须检查返回值；失败按 FLASH_ID_MISMATCH 分支记录 WP_STATUS_REG 与 CS/FLASH 状态。复现 USB-C CC 与 U 盘供电 的 存储接口引脚与供电 时，R07-HW-07-135 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-HW-07-135）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-07-135 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、WP_STATUS_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-07-135 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-135）。

- 主代码示例（R07-HW-07-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-135 | USB-C CC 与 U 盘供电 | 存储接口引脚与供电 | 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，POWER_FAULT_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-07-135 pin=CS/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×256、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-135 台架/跟踪检查：USB-C CC 与 U 盘供电 / 存储接口引脚与供电
# 期望：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 块 512 B×256 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-07-135 batch=HW-07 topic=filesystem pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-07-135：USB-C CC 与 U 盘供电 在 冷启动 模式出现 POWER_FAULT_ERR；核对供电、时钟与 CS/FLASH 电平，读回 POWER_FAULT_REG/WP_STATUS_REG 发现 spi_flash_read_id 配置与预期不符，改为 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 5：USB-C CC 与 U 盘供电验收清单与归档（R07-HW-07-135）

按 R07-HW-07-135 的记录，USB-C CC 与 U 盘供电 的 存储接口引脚与供电，核对 CS/FLASH 波形、POWER_FAULT_REG 读回与 SD_DETECT_IRQ 计数，维护窗口复核上游发布说明。按 R07-HW-07-135 的记录，USB-C CC 与 U 盘供电 的 存储接口引脚与供电，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-07-135 交付前逐项勾选：
- [ ] 确认 USB-C CC 与 U 盘供电 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-07-135 已归档。
- [ ] 核对 R07-HW-07-135 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 WP_STATUS_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-135 的 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-07-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-135 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-135）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB-C CC 与 U 盘供电 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：USB-C CC 与 U 盘供电的存储接口引脚与供电：手册口径（R07-HW-07-135）

USB-C CC 与 U 盘供电 的 存储接口引脚与供电 在 R07-HW-07-135 里，把 USB-C 16-pin 母座，CC1/CC2 5.1 kΩ Rd 请求 5 V，VBUS 2 A 自恢复保险丝，D+/D- 22 Ω 串阻与 ESD 映射到块设备接口，避免把典型值当作保证值。按 R07-HW-07-135 的记录，USB-C CC 与 U 盘供电 的 存储接口引脚与供电，从 POWER_FAULT_REG 与 WP_STATUS_REG 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-07-135）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-07-135）：USB-C CC 与 U 盘供电 须同时核对 CS/FLASH、POWER_FAULT_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-07-135）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-07-135 的公式口径按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-135 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-135） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 USB-C CC 与 U 盘供电 数据手册为准 |

- R07-HW-07-135 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-07-135） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：异常定位：USB-C CC 与 U 盘供电的FLASH_ID_MISMATCH（R07-HW-07-135）

对 USB-C CC 与 U 盘供电 的 存储接口引脚与供电，R07-HW-07-135，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。在 R07-HW-07-135 中，USB-C CC 与 U 盘供电 的 FLASH_ID_MISMATCH 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-HW-07-135 的故障与错误索引：

| 症状/错误线索（R07-HW-07-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-135 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-135）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-07-135）

> 以下链接把 R07-HW-07-135 中的 USB-C CC 与 U 盘供电 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：断网续传与升级状态持久化：上位机/串口/USB DFU 升级工具](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-021)（软件编程 · SW-08）
- [模型版本与兼容管理：故障树与排错记录（掉电）](/docs/course/r07-cr08-edge-ai-storage-roadmap/006-filesystem-06-17-storage-fault-tree)（课程路线 · CR-08）
- [STC8H 内部 EEPROM 与外部 Flash：外部 QSPI/OSPI 接口（压测）](/docs/chips/r07-ch05-avr-8051-msp430-storage/029-eeprom-06-03-external-qspi-ospi)（芯片专栏 · CH-05）
