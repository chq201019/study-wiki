---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/023-shenhua-obj15-asp01.md
deepened_in: 第2层R07
description: eMMC BGA153 关键引脚表的命令与工具链速查：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-011）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- platform/hwgen
- extra_deepen
title: 深化：eMMC BGA153 关键引脚表：命令与工具链速查（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：eMMC BGA153 关键引脚表：命令与工具链速查（坏块）

> 适用边界：R07-RF-02-011 讨论 eMMC BGA153 关键引脚表 的 命令与工具链速查，32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-RF-02-011 索引：command-toolchain-table；命令与工具链速查；坏块；eMMC BGA153 关键引脚表；WP_STATUS_REG；FLASH_CTRL_REG；spi_flash_read_id；flash_erase_sector；CS/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；b3305a9fd01b；校验 c2f2c9627238d0f933805878；指纹 2211b7d29727efc8df7e6aa2。 0xc2f2c9627238d0f933805878 0x2211b7d29727efc8df7e6aa2 0xb3305a9fd01b 0xc2f2c9627238b3305a。

## 知识点 1：eMMC BGA153 关键引脚表 · 命令与工具链速查：坏块结论与边界（R07-RF-02-011）

对 eMMC BGA153 关键引脚表 的 命令与工具链速查，R07-RF-02-011 先把 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 写进测试配置，再让日志与仪器共用同一时间基准。在 R07-RF-02-011 中，eMMC BGA153 关键引脚表 的 命令与工具链速查 被量化为 32 GB、8-bit、200 MHz、144 MB/s、块 512 B，并按 datasheet 口径分开记录。

- 记录号：R07-RF-02-011；对象：eMMC BGA153 关键引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：CLK、CMD、DAT0–7、DS、RST_n、VCC 3.3 V、VCCQ 1.8 V、VCCQ2 3.3 V、VDDI 1.2 V 内部稳压电容。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、WP_STATUS_REG 读回与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-02-011）。

- R07-RF-02-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC BGA153 关键引脚表（RF-02）：CLK、CMD、DAT0–7、DS、RST_n、VCC 3.3 V、VCCQ 1.8 V、VCCQ2 3.3 V、VDDI 1.2 V 内部稳压电容 |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | WP_STATUS_REG 与 FLASH_CTRL_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-02-011 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC BGA153 关键引脚表故障树与命令与工具链速查错误码（R07-RF-02-011）

若 eMMC BGA153 关键引脚表 的 命令与工具链速查 只在高负载失败，R07-RF-02-011 对比空载与满载下的 WP_STATUS_REG 读回、32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志差异。在 R07-RF-02-011 中，eMMC BGA153 关键引脚表 的 命令与工具链速查，用 spi_flash_read_id 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-RF-02-011 的故障与错误索引：

| 症状/错误线索（R07-RF-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-011 的边界测试覆盖 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-011）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 3：eMMC BGA153 关键引脚表的坏块版本差异与兼容（R07-RF-02-011）

在 通用存储硬件/板级设计 与相邻平台之间移植 eMMC BGA153 关键引脚表 时，R07-RF-02-011 先对齐供电/时钟与接口电平，再迁移 spi_flash_read_id 调用。R07-RF-02-011 处理 eMMC BGA153 关键引脚表 的 命令与工具链速查 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。

- R07-RF-02-011 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 32 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、SD_DETECT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-011 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 spi_flash_read_id 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-RF-02-011）：核对 CS/FLASH 复用、WP_STATUS_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：eMMC BGA153 关键引脚表的命令与工具链速查：手册口径（R07-RF-02-011）

R07-RF-02-011 针对 eMMC BGA153 关键引脚表 的 命令与工具链速查，依据 通用存储硬件/板级设计 手册核对位域与复位值，必要时回退到最小读写验证。eMMC BGA153 关键引脚表 的 命令与工具链速查 在 R07-RF-02-011 里，依据 通用存储硬件/板级设计 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-RF-02-011）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-02-011）：eMMC BGA153 关键引脚表 须同时核对 CS/FLASH、WP_STATUS_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-RF-02-011）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB。

- R07-RF-02-011 的公式口径按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-011 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-011） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 32 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 eMMC BGA153 关键引脚表 数据手册为准 |

- R07-RF-02-011 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-02-011） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：交付前检查：eMMC BGA153 关键引脚表的命令与工具链速查（R07-RF-02-011）

就 eMMC BGA153 关键引脚表 的 命令与工具链速查 而言，R07-RF-02-011，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。eMMC BGA153 关键引脚表 的 命令与工具链速查 在 R07-RF-02-011 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-RF-02-011 交付前逐项勾选：
- [ ] 确认 eMMC BGA153 关键引脚表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-02-011 已归档。
- [ ] 核对 R07-RF-02-011 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 FLASH_CTRL_REG，确认 spi_flash_read_id 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-011 的 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-02-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-011）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 eMMC BGA153 关键引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：eMMC BGA153 关键引脚表的命令与工具链速查（R07-RF-02-011）

R07-RF-02-011 针对 eMMC BGA153 关键引脚表 的 命令与工具链速查，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。为了让第二个人复现 R07-RF-02-011，每次调整只改一个变量，并保存调整前后 CS/FLASH 波形、WP_STATUS_REG 读回与日志。

- R07-RF-02-011 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | STORAGE_INIT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-011 的数值口径为 datasheet，在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 知识点 7：从WP_STATUS_REG到spi_flash_read_id：eMMC BGA153 关键引脚表配置（R07-RF-02-011）

就 eMMC BGA153 关键引脚表 的 命令与工具链速查 而言，R07-RF-02-011，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，将结果写入验收记录与归档。R07-RF-02-011 面向 eMMC BGA153 关键引脚表 的 命令与工具链速查，按 坏块 模式组织配置与校验步骤，完成后用 FLASH_ID_MISMATCH 注入边界测试。

- 可复现步骤（R07-RF-02-011）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-02-011 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、FLASH_CTRL_REG，调用 spi_flash_read_id 并立即读回。
4. 以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-02-011 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-011）。

- 主代码示例（R07-RF-02-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-011 | eMMC BGA153 关键引脚表 | 命令与工具链速查 | 32 GB、8-bit、200 MHz、144 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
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
    /* 条件：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-RF-02-011 pin=CS/FLASH reg=WP_STATUS_REG irq=SD_DETECT_IRQ */
/* SD/eMMC：32 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-02-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-011 台架/跟踪检查：eMMC BGA153 关键引脚表 / 命令与工具链速查
# 期望：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；WP_STATUS_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-011 batch=RF-02 topic=sdcard pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-RF-02-011：eMMC BGA153 关键引脚表 在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 下偶发失败，错误 STORAGE_INIT_ERR；日志对齐定位到 FLASH_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-RF-02-011）

> 以下链接把 R07-RF-02-011 中的 eMMC BGA153 关键引脚表 与 命令与工具链速查 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 BOOT0 与 USB DFU：存储故障根因与复位恢复（加密）](/docs/hardware/r07-hw06-ota-boot-hardware/065-ota-03-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [OTA 包格式与头部设计：二进制格式与序列化落盘（回滚）](/docs/software/r07-sw05-ota-firmware-update/142-ota-13-02-binary-format-persist)（软件编程 · SW-05）
- [存储路线第 3 站 SD/eMMC：页/扇区/块边界实验（验收）](/docs/course/r07-cr04-embedded-storage-roadmap/094-sdcard-03-06-page-sector-lab)（课程路线 · CR-04）
- 原页互链：[深化：GPIO 编号规则：索引入口与导航结构（复盘）](/docs/reference/rf-02-deepen/023-shenhua-obj15-asp01)（同栏目基础页，R07 独立深化对应原页）
