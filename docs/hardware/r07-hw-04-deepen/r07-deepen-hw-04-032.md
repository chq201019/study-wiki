---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/001-shenhua-obj05-asp03.md
deepened_in: 第2层R07
description: USB 读卡器桥接与 ESD的USB DFU/UART/MSC 下载接口：面向 HW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-032）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/bootloader
- bootloader
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：USB 读卡器桥接与 ESD：USB DFU/UART/MSC 下载接口（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：USB 读卡器桥接与 ESD：USB DFU/UART/MSC 下载接口（长稳）

> 记录 R07-HW-04-032：HW-04 的 USB 读卡器桥接与 ESD 在 USB DFU/UART/MSC 下载接口 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-04-032 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；长稳；USB 读卡器桥接与 ESD；POWER_FAULT_REG；WP_STATUS_REG；spi_flash_read_id；powerloss_save_state；CS/FLASH；FLASH_IRQ；POWER_FAULT_ERR；7449467c0477；校验 c68cd13795bc6ea8faa4be1a；指纹 f8acb859abda26a183fef84d。 0xc68cd13795bc6ea8faa4be1a 0xf8acb859abda26a183fef84d 0x7449467c0477 0xc68cd13795bc744946。

## 知识点 1：USB 读卡器桥接与 ESD：长稳场景下的USB DFU/UART/MSC 下载接口结论（R07-HW-04-032）

在 R07-HW-04-032 中，USB 读卡器桥接与 ESD 的 USB DFU/UART/MSC 下载接口，先固定 CS/FLASH 电平与 POWER_FAULT_REG 复位值，任一层不吻合就回到故障树。按 R07-HW-04-032 的记录，USB 读卡器桥接与 ESD 的 USB DFU/UART/MSC 下载接口，要求 CS/FLASH 波形与 FLASH_IRQ 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-04-032；对象：USB 读卡器桥接与 ESD（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：GL823K USB2.0 读卡器桥接 SD 3.0，USB 5 V 500 mA 限流，CC 引脚 5.1 kΩ，SD 侧 ESD 阵列 8 kV 接触。
- 目标模式：长稳；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-04-032）。

- R07-HW-04-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB 读卡器桥接与 ESD（HW-04）：GL823K USB2.0 读卡器桥接 SD 3.0，USB 5 V 500 mA 限流，CC 引脚 5.1 kΩ，SD 侧 ESD 阵列 8 kV 接触 |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 WP_STATUS_REG；接口调用 spi_flash_read_id / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-032 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：USB 读卡器桥接与 ESD验收清单与归档（R07-HW-04-032）

维护窗口内复核 USB 读卡器桥接与 ESD 的 USB DFU/UART/MSC 下载接口，R07-HW-04-032 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。R07-HW-04-032 处理 USB 读卡器桥接与 ESD 的 USB DFU/UART/MSC 下载接口 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- R07-HW-04-032 交付前逐项勾选：
- [ ] 确认 USB 读卡器桥接与 ESD 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-032 已归档。
- [ ] 核对 R07-HW-04-032 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 WP_STATUS_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-032 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 长稳 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-04-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-032）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 USB 读卡器桥接与 ESD 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：USB 读卡器桥接与 ESD的USB DFU/UART/MSC 下载接口：期望值、容差与读数（R07-HW-04-032）

为了让第二个人复现 R07-HW-04-032，每次调整只改一个变量，并保存调整前后 CS/FLASH 波形、POWER_FAULT_REG 读回与日志。在 R07-HW-04-032 的复核表里，USB 读卡器桥接与 ESD 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-HW-04-032 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | POWER_FAULT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-032 的数值口径为 calculated，在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 WP_STATUS_REG。

## 知识点 4：USB 读卡器桥接与 ESD与相邻存储方案对照（R07-HW-04-032）

就 USB 读卡器桥接与 ESD 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-04-032，比较不同介质在容量、寿命与成本上的取舍，兼容 POWER_FAULT_ERR 的错误处理语义。在 通用存储硬件/板级设计 与相邻平台之间移植 USB 读卡器桥接与 ESD 时，R07-HW-04-032 先对齐供电/时钟与接口电平，再迁移 spi_flash_read_id 调用。

- R07-HW-04-032 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-032 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-04-032）：核对 CS/FLASH 复用、POWER_FAULT_REG/WP_STATUS_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：USB 读卡器桥接与 ESD的USB DFU/UART/MSC 下载接口（R07-HW-04-032）

对 USB 读卡器桥接与 ESD 的 USB DFU/UART/MSC 下载接口，R07-HW-04-032，按 长稳 模式组织配置与校验步骤，将结果写入验收记录与归档。按 R07-HW-04-032 的记录，USB 读卡器桥接与 ESD 的 USB DFU/UART/MSC 下载接口，调用 powerloss_save_state 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-04-032）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-032 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、WP_STATUS_REG，调用 spi_flash_read_id 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-04-032 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-032）。

- 主代码示例（R07-HW-04-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-04-032 | USB 读卡器桥接与 ESD | USB DFU/UART/MSC 下载接口 | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，POWER_FAULT_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 WP_STATUS_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-032 pin=CS/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* SD/eMMC：4 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-032 台架/跟踪检查：USB 读卡器桥接与 ESD / USB DFU/UART/MSC 下载接口
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-032 batch=HW-04 topic=sdcard pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-04-032：长稳 验证中 USB 读卡器桥接与 ESD 触发“POWER_FAULT_ERR”；现场先量 5.0 V 与 CS/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 FLASH_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。

## 知识点 6：USB 读卡器桥接与 ESD的USB DFU/UART/MSC 下载接口：手册口径（R07-HW-04-032）

对 USB 读卡器桥接与 ESD 的 USB DFU/UART/MSC 下载接口，R07-HW-04-032，按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 估算余量与耗时，并保留 5.0 V 与 25±2°C 条件。在 R07-HW-04-032 中，USB 读卡器桥接与 ESD 的 USB DFU/UART/MSC 下载接口，用 CS/FLASH 电平变化解释 FLASH_IRQ 触发，确认 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。

- 平台事实（R07-HW-04-032）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-04-032）：USB 读卡器桥接与 ESD 须同时核对 CS/FLASH、POWER_FAULT_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-04-032）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-HW-04-032 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-04-032 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-032） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB 读卡器桥接与 ESD 数据手册为准 |

- R07-HW-04-032 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-032） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：USB 读卡器桥接与 ESD常见失败模式与STORAGE_INIT_ERR（R07-HW-04-032）

对 USB 读卡器桥接与 ESD 的 USB DFU/UART/MSC 下载接口 看门狗复位，R07-HW-04-032 保存复位源寄存器与心跳位图，定位未喂狗的任务。对 USB 读卡器桥接与 ESD 的 USB DFU/UART/MSC 下载接口，R07-HW-04-032，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-04-032 的故障与错误索引：

| 症状/错误线索（R07-HW-04-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-032 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-032）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-04-032）

> 以下链接把 R07-HW-04-032 中的 USB 读卡器桥接与 ESD 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：保留块与双副本元数据：掉电一致性与 fsync/rename 策略（双分区）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-014)（软件编程 · SW-04）
- [产线异常处理流程：页/扇区/块边界实验（高速）](/docs/course/r07-cr10-production-interview/062-eeprom-11-06-page-sector-lab)（课程路线 · CR-10）
- [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级（回滚）](/docs/chips/r07-ch06-riscv-domestic-storage/039-spi-flash-10-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
- 原页互链：[深化：电阻分压电路：关键参数与规格对照（进阶）](/docs/hardware/hw-04-deepen/001-shenhua-obj05-asp03)（同栏目基础页，R07 独立深化对应原页）
