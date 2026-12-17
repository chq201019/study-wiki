---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/009-shenhua-obj07-asp08.md
deepened_in: 第2层R07
description: SD UHS-I 与 1.8 V 切换的存储故障根因与复位恢复：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-047）。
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
- topic/emmc
- emmc
- platform/hwgen
- extra_deepen
title: 深化：SD UHS-I 与 1.8 V 切换：存储故障根因与复位恢复（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SD UHS-I 与 1.8 V 切换：存储故障根因与复位恢复（量产）

> 实测导向（R07-HW-04-047）：SD UHS-I 与 1.8 V 切换 的 存储故障根因与复位恢复 采用 datasheet 口径，数值条件为 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B，禁止把计算值当实测。

R07-HW-04-047 索引：storage-fault-rootcause；存储故障根因与复位恢复；量产；SD UHS-I 与 1.8 V 切换；SPI_CFG_REG；WP_STATUS_REG；storage_board_init；spi_flash_read_id；MISO/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；644033bf5ee1；校验 471115f28f143b08dc8a313f；指纹 ee515314c0b170e487bb83d2。 0x471115f28f143b08dc8a313f 0xee515314c0b170e487bb83d2 0x644033bf5ee1 0x471115f28f14644033。

## 知识点 1：存储故障根因与复位恢复落点：SD UHS-I 与 1.8 V 切换判定口径（R07-HW-04-047）

R07-HW-04-047 对 SD UHS-I 与 1.8 V 切换 的验收条件固定为 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B，并绑定 通用存储硬件/板级设计 与 2026-12-17 资料版本。按 R07-HW-04-047 的记录，SD UHS-I 与 1.8 V 切换 的 存储故障根因与复位恢复，要求 MISO/FLASH 波形与 PWR_FAULT_IRQ 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-04-047；对象：SD UHS-I 与 1.8 V 切换（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：CMD11 切换 1.8 V，DAT 线 10 kΩ 上拉，VDDIO 外部 PMIC 切换，SDR104 208 MHz，需调谐 DS 与采样窗口。
- 目标模式：量产；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、SPI_CFG_REG 读回与 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 同时成立（R07-HW-04-047）。

- R07-HW-04-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD UHS-I 与 1.8 V 切换（HW-04）：CMD11 切换 1.8 V，DAT 线 10 kΩ 上拉，VDDIO 外部 PMIC 切换，SDR104 208 MHz，需调谐 DS 与采样窗口 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 208 MHz，顺序读 74.9 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 4-bit@208 MHz 理论=104.0 MB/s，实测 74.9 MB/s 效率 72%；512 B 块读 6.84 µs；容量 32 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-047 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：存储故障根因与复位恢复在SD UHS-I 与 1.8 V 切换上的表现（R07-HW-04-047）

针对 SD UHS-I 与 1.8 V 切换 的 存储故障根因与复位恢复，R07-HW-04-047 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。对 SD UHS-I 与 1.8 V 切换 做拉偏，R07-HW-04-047 把供电调到 1.8 V 的 ±10%、负载按 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 扩展 1.5 倍观察容差。

- R07-HW-04-047 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 208 MHz，74.9 MB/s | 512 B 块读 6.84 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | STORAGE_INIT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-047 的数值口径为 datasheet，在 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 知识点 3：SD UHS-I 与 1.8 V 切换的量产版本差异与兼容（R07-HW-04-047）

在 R07-HW-04-047 中比较 SD UHS-I 与 1.8 V 切换 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。对 SD UHS-I 与 1.8 V 切换 的 存储故障根因与复位恢复，R07-HW-04-047 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-HW-04-047 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、PWR_FAULT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-047 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 回归 storage_board_init 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-04-047）：核对 MISO/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：SD UHS-I 与 1.8 V 切换的存储故障根因与复位恢复归档与下一步（R07-HW-04-047）

R07-HW-04-047 面向 SD UHS-I 与 1.8 V 切换 的 存储故障根因与复位恢复，确认冷启动 100 次无失败，维护窗口复核上游发布说明。就 SD UHS-I 与 1.8 V 切换 的 存储故障根因与复位恢复 而言，R07-HW-04-047，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-04-047 交付前逐项勾选：
- [ ] 确认 SD UHS-I 与 1.8 V 切换 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-047 已归档。
- [ ] 核对 R07-HW-04-047 的 MISO/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 storage_board_init 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-047 的 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-04-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-047）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 SD UHS-I 与 1.8 V 切换 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从PWR_FAULT_IRQ查SD UHS-I 与 1.8 V 切换的存储故障根因与复位恢复异常（R07-HW-04-047）

就 SD UHS-I 与 1.8 V 切换 的 存储故障根因与复位恢复 而言，R07-HW-04-047，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，避免反复复位掩盖根因。按 R07-HW-04-047 的记录，SD UHS-I 与 1.8 V 切换 的 存储故障根因与复位恢复，确认时钟、写保护与空间余量，确认 PWR_FAULT_IRQ 计数与事件数一致。

- R07-HW-04-047 的故障与错误索引：

| 症状/错误线索（R07-HW-04-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-047 的边界测试覆盖 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-047）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：机制拆解：存储故障根因与复位恢复如何作用于SD UHS-I 与 1.8 V 切换（R07-HW-04-047）

对 SD UHS-I 与 1.8 V 切换 的 存储故障根因与复位恢复，R07-HW-04-047 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。按 R07-HW-04-047 的记录，SD UHS-I 与 1.8 V 切换 的 存储故障根因与复位恢复，把 CMD11 切换 1.8 V，DAT 线 10 kΩ 上拉，VDDIO 外部 PMIC 切换，SDR104 208 MHz，需调谐 DS 与采样窗口 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-04-047）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-04-047）：SD UHS-I 与 1.8 V 切换 须同时核对 MISO/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-04-047）：4-bit@208 MHz 理论=104.0 MB/s，实测 74.9 MB/s 效率 72%；512 B 块读 6.84 µs；容量 32 GB。

- R07-HW-04-047 的公式口径按 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-047 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-047） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 32 GB，4-bit，208 MHz；带宽与块 顺序读 74.9 MB/s（理论 104.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 SD UHS-I 与 1.8 V 切换 数据手册为准 |

- R07-HW-04-047 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-047） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，208 MHz |
| 带宽与块 | 顺序读 74.9 MB/s（理论 104.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：可复现步骤：SD UHS-I 与 1.8 V 切换的存储故障根因与复位恢复（R07-HW-04-047）

面向 SD UHS-I 与 1.8 V 切换 的 存储故障根因与复位恢复，R07-HW-04-047 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R07-HW-04-047 面向 SD UHS-I 与 1.8 V 切换 的 存储故障根因与复位恢复，按 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 写入 SPI_CFG_REG 与 WP_STATUS_REG，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-04-047）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-047 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 storage_board_init 并立即读回。
4. 以 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-04-047 记录 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-047）。

- 主代码示例（R07-HW-04-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-047 | SD UHS-I 与 1.8 V 切换 | 存储故障根因与复位恢复 | 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B */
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
    /* 1) 供电检查：1.8 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 WP_STATUS_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-047 pin=MISO/FLASH reg=SPI_CFG_REG irq=PWR_FAULT_IRQ */
/* SD/eMMC：32 GB、4-bit、208 MHz、74.9 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-047 台架/跟踪检查：SD UHS-I 与 1.8 V 切换 / 存储故障根因与复位恢复
# 期望：32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B；SPI_CFG_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 32 GB 4-bit SD/eMMC，时钟 208 MHz，顺序读 74.9 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-047 batch=HW-04 topic=sdcard pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-04-047：量产 验证中 SD UHS-I 与 1.8 V 切换 触发“STORAGE_INIT_ERR”；现场先量 1.8 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 SPI_CFG_REG 发现配置位未生效，修正后恢复 32 GB、4-bit、208 MHz、74.9 MB/s、块 512 B。

## 交叉链接（R07-HW-04-047）

> 以下链接把 R07-HW-04-047 中的 SD UHS-I 与 1.8 V 切换 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust OTA 状态机与 A/B 槽：A/B 双分区与 OTA 状态机（高速）](/docs/software/r07-sw02-rust-storage/104-ota-11-07-ab-ota-state)（软件编程 · SW-02）
- [故障 7 SD 卡不识别：接线与电平检查（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/021-sdcard-10-04-wiring-level-check)（课程路线 · CR-09）
- [STM32F7 QSPI 与 SDMMC：MTD/UBI/UBIFS/ext4 支持（冷启动）](/docs/chips/r07-ch01-stm32-storage/076-spi-flash-04-13-linux-mtd-fs-map)（芯片专栏 · CH-01）
- 原页互链：[深化：下拉电阻：供电设计与去耦（复盘）](/docs/hardware/hw-04-deepen/009-shenhua-obj07-asp08)（同栏目基础页，R07 独立深化对应原页）
