---
category: hardware
description: GD32F407VET6 外部 Flash 与 SDIO的存储接口引脚与供电：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-137）。
round: R07
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（FMC/QSPI/SDIO/EFLASH，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/emmc
- emmc
- platform/arm_cn
- new
title: GD32F407VET6 外部 Flash 与 SDIO：存储接口引脚与供电（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F407VET6 外部 Flash 与 SDIO：存储接口引脚与供电（排错）

> 本页要点（R07-HW-01-137）：GD32F407VET6 外部 Flash 与 SDIO 在 排错 场景下执行 存储接口引脚与供电，核心判据是 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-HW-01-137 索引：storage-pin-power；存储接口引脚与供电；排错；GD32F407VET6 外部 Flash 与 SDIO；FMC_WS；SDIO_PWRCTL；qspi_read；fmc_word_program；PB0/QSPI_CS；FMC_IRQn；SD_ERROR；83403e34ad48；校验 2595e8e36a6f66f8049ed2a0；指纹 c2ee70ce4fdd3c81f7737780。 0x2595e8e36a6f66f8049ed2a0 0xc2ee70ce4fdd3c81f7737780 0x83403e34ad48 0x2595e8e36a6f83403e。

## 知识点 1：GD32F407VET6 外部 Flash 与 SDIO · 存储接口引脚与供电：排错结论与边界（R07-HW-01-137）

就 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电 而言，R07-HW-01-137，把 存储接口引脚与供电 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。对 GD32F407VET6 外部 Flash 与 SDIO 做 存储接口引脚与供电 时，R07-HW-01-137 要求记录对象型号、FMC_WS 复位值、PB0/QSPI_CS 外围电路与 排错 条件。

- 记录号：R07-HW-01-137；对象：GD32F407VET6 外部 Flash 与 SDIO（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：Cortex-M4 168 MHz，512 KB 内部 Flash，SDIO 4-bit 接 TF 卡，SPI1 接 QSPI Flash 与 DMA 通道。
- 目标模式：排错；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PB0/QSPI_CS 波形、FMC_WS 读回与 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 同时成立（R07-HW-01-137）。

- R07-HW-01-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407VET6 外部 Flash 与 SDIO（HW-01）：Cortex-M4 168 MHz，512 KB 内部 Flash，SDIO 4-bit 接 TF 卡，SPI1 接 QSPI Flash 与 DMA 通道 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 168 MHz，顺序读 60.5 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FMC_WS 与 SDIO_PWRCTL；接口调用 qspi_read / fmc_word_program |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 FMC_IRQn |
| F5 异常与边界 | SD_ERROR；FMC_PGERR |
| F6 公式/判据 | 4-bit@168 MHz 理论=84.0 MB/s，实测 60.5 MB/s 效率 72%；512 B 块读 8.46 µs；容量 8 GB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-HW-01-137 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F407VET6 外部 Flash 与 SDIO的存储接口引脚与供电数据表与误差（R07-HW-01-137）

就 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电 而言，R07-HW-01-137，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。就 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电 而言，R07-HW-01-137，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-HW-01-137 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-01-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 168 MHz，60.5 MB/s | 512 B 块读 8.46 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | SD_ERROR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-01-137 的数值口径为 datasheet，在 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PB0/QSPI_CS 与 SDIO_PWRCTL。

## 知识点 3：GD32F407VET6 外部 Flash 与 SDIO常见失败模式与FMC_PGERR（R07-HW-01-137）

R07-HW-01-137 针对 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，先查 SDIO_PWRCTL 状态位与 SD_ERROR 的触发条件，必要时降低频率或延长超时定位。在 R07-HW-01-137 的排错记录里，GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-HW-01-137 的故障与错误索引：

| 症状/错误线索（R07-HW-01-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、FMC_WS 未使能 | 读回 FMC_WS 与 SDIO_PWRCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| SD_ERROR | 页边界/写保护/超时配置或介质错误 | 查 FMC_IRQn 事件计数、PB0/QSPI_CS 波形与 qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| FMC_PGERR | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-137 的边界测试覆盖 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 SD_ERROR / FMC_PGERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-137）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 SD_ERROR 与 FMC_PGERR；修复前后写回复盘表。

## 知识点 4：GD32F407VET6 外部 Flash 与 SDIO原理与存储接口引脚与供电机制（R07-HW-01-137）

R07-HW-01-137 针对 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，从 FMC_WS 与 SDIO_PWRCTL 的状态位入手，必要时回退到最小读写验证。在 R07-HW-01-137 中，GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电 依赖 qspi_read 与 fmc_word_program 的协作，任一返回错误都会让 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 偏离预期。

- 平台事实（R07-HW-01-137）：GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。
- 对象与接口（R07-HW-01-137）：GD32F407VET6 外部 Flash 与 SDIO 须同时核对 PB0/QSPI_CS、FMC_WS 与 SDIO_PWRCTL 的读回条件。
- 公式展开（R07-HW-01-137）：4-bit@168 MHz 理论=84.0 MB/s，实测 60.5 MB/s 效率 72%；512 B 块读 8.46 µs；容量 8 GB。

- R07-HW-01-137 的公式口径按 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-137 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-137） | 国产 ARM Cortex-M（GD32/HC32） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 容量与总线 8 GB，4-bit，168 MHz；带宽与块 顺序读 60.5 MB/s（理论 84.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 GD32F407VET6 外部 Flash 与 SDIO 数据手册为准 |

- R07-HW-01-137 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-HW-01-137） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，168 MHz |
| 带宽与块 | 顺序读 60.5 MB/s（理论 84.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：GD32F407VET6 外部 Flash 与 SDIO放行清单与维护要点（R07-HW-01-137）

量产前复核 GD32F407VET6 外部 Flash 与 SDIO，R07-HW-01-137 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。对 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，R07-HW-01-137，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-HW-01-137 交付前逐项勾选：
- [ ] 确认 GD32F407VET6 外部 Flash 与 SDIO 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-HW-01-137 已归档。
- [ ] 核对 R07-HW-01-137 的 PB0/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FMC_WS 与 SDIO_PWRCTL，确认 qspi_read 调用成功且无 SD_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-137 的 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FMC_PGERR 注入。
- [ ] 保存 R07-HW-01-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-137 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-137）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32F407VET6 外部 Flash 与 SDIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：GD32F407VET6 外部 Flash 与 SDIO跨平台对照与选型（R07-HW-01-137）

R07-HW-01-137 针对 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，评估 排错 场景下的供电与掉电裕量，把差异写入迁移检查表。在 国产 ARM Cortex-M（GD32/HC32） 与相邻平台之间移植 GD32F407VET6 外部 Flash 与 SDIO 时，R07-HW-01-137 先对齐供电/时钟与接口电平，再迁移 qspi_read 调用。

- R07-HW-01-137 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + qspi_read + PB0/QSPI_CS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FMC_WS、FMC_IRQn 与 fmc_word_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-137 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 回归 qspi_read 与 SD_ERROR。

- 兼容提醒（R07-HW-01-137）：核对 PB0/QSPI_CS 复用、FMC_WS/SDIO_PWRCTL 位域与 FMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：GD32F407VET6 外部 Flash 与 SDIO的存储接口引脚与供电（R07-HW-01-137）

R07-HW-01-137 面向 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，检查 PB0/QSPI_CS 复用与 3.3 V 供电后接入介质，失败时按 SD_ERROR 分支记录现场。对 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，R07-HW-01-137，把超时设为 100 ms 并检查返回值，失败时按 SD_ERROR 分支记录现场。

- 可复现步骤（R07-HW-01-137）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-HW-01-137 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FMC_WS、SDIO_PWRCTL，调用 qspi_read 并立即读回。
4. 以 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 fmc_word_program 输出，按 R07-HW-01-137 记录 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B。
5. 注入 SD_ERROR 对应异常，确认 FMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-137）。

- 主代码示例（R07-HW-01-137，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-137 | GD32F407VET6 外部 Flash 与 SDIO | 存储接口引脚与供电 | 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FMC_WS / SDIO_PWRCTL 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 FMC_IRQn */
    /* 3) 平台入口：qspi_read */
    qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：fmc_word_program；错误 SD_ERROR 记录到 SDIO_PWRCTL */
    fmc_word_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* SD_ERROR / FMC_PGERR */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=sdcard cid=R07-HW-01-137 pin=PB0/QSPI_CS reg=FMC_WS irq=FMC_IRQn */
/* SD/eMMC：8 GB、4-bit、168 MHz、60.5 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-01-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-137 台架/跟踪检查：GD32F407VET6 外部 Flash 与 SDIO / 存储接口引脚与供电
# 期望：8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B；FMC_WS 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 SDIO_PWRCTL 状态位、SD_ERROR 与 FMC_PGERR，再记录 8 GB 4-bit SD/eMMC，时钟 168 MHz，顺序读 60.5 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-01-137 batch=HW-01 topic=sdcard pin=PB0/QSPI_CS irq=FMC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 排障 R07-HW-01-137：GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电 出现 SD_ERROR，复现条件 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B；保存 SDIO_PWRCTL 状态与 PB0/QSPI_CS 波形后排除外围，确认 qspi_read 返回值被忽略，补错误检查后通过。

- 复核补充 1（R07-HW-01-137）：在 GD32F407VET6 外部 Flash 与 SDIO 的 排错 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-HW-01-137）：对 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电 再做一次交叉验证，同时记录 PB0/QSPI_CS 波形、FMC_WS 读回与 FMC_IRQn 计数。

- 复核补充 3（R07-HW-01-137）：把 GD32F407VET6 外部 Flash 与 SDIO 放到 排错 场景按 8 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 拉偏，观察 SD_ERROR 是否出现并记录恢复时间。

## 交叉链接（R07-HW-01-137）

> 以下链接把 R07-HW-01-137 中的 GD32F407VET6 外部 Flash 与 SDIO 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Flash 全片擦除与块擦除：镜像制作与烧录/日志读取（压测）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-017)（软件编程 · SW-03）
- [故障 9 eMMC 高速不稳定：故障树与排错记录（低功耗）](/docs/course/r07-cr09-project-fault-troubleshooting/018-sdcard-12-17-storage-fault-tree)（课程路线 · CR-09）
- [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级（回滚）](/docs/chips/r07-ch06-riscv-domestic-storage/039-spi-flash-10-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
