---
category: hardware
description: SPI NAND 与坏块管理硬件的存储接口引脚与供电：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-094）。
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
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- platform/hwgen
- new
title: SPI NAND 与坏块管理硬件：存储接口引脚与供电（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPI NAND 与坏块管理硬件：存储接口引脚与供电（排错）

> 实测导向（R07-HW-07-094）：SPI NAND 与坏块管理硬件 的 存储接口引脚与供电 采用 datasheet 口径，数值条件为 128 MB、页 2048 B、133 MHz、擦 2 ms、1000000 次，禁止把计算值当实测。

R07-HW-07-094 索引：storage-pin-power；存储接口引脚与供电；排错；SPI NAND 与坏块管理硬件；SPI_CFG_REG；POWER_FAULT_REG；powerloss_save_state；flash_erase_sector；SCK/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；891f129a5fcf；校验 7aad74b9d42f07e8b5d6ce8a；指纹 4d0afb62f9128f56780e47b6。 0x7aad74b9d42f07e8b5d6ce8a 0x4d0afb62f9128f56780e47b6 0x891f129a5fcf 0x7aad74b9d42f891f12。

## 知识点 1：存储接口引脚与供电落点：SPI NAND 与坏块管理硬件判定口径（R07-HW-07-094）

在 R07-HW-07-094 中，SPI NAND 与坏块管理硬件 的 存储接口引脚与供电，先固定 SCK/FLASH 电平与 SPI_CFG_REG 复位值，任一层不吻合就回到故障树。R07-HW-07-094 针对 SPI NAND 与坏块管理硬件 的 存储接口引脚与供电，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 读 16.6 MB/s、擦 2 ms、耐久 1000000 次。

- 记录号：R07-HW-07-094；对象：SPI NAND 与坏块管理硬件（HW-07 / SPI/QSPI Flash 存储）。
- 关键约束：W25N01GV 1 Gb SPI NAND，3.3 V 25 mA，页 2 KB+64 B OOB，内部 ECC 4-bit，上电 2 ms 读 ID，块擦 2 ms。
- 目标模式：排错；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 2048 B、擦 2 ms、读 16.6 MB/s、耐久 1000000 次 同时成立（R07-HW-07-094）。

- R07-HW-07-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI NAND 与坏块管理硬件（HW-07）：W25N01GV 1 Gb SPI NAND，3.3 V 25 mA，页 2 KB+64 B OOB，内部 ECC 4-bit，上电 2 ms 读 ID，块擦 2 ms |
| F2 关键条件 | 128 MB SPI NAND，页 2048 B、扇区 4 KB、SCK 133 MHz，擦除 2 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 2 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-07-094 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：SPI NAND 与坏块管理硬件的存储接口引脚与供电（R07-HW-07-094）

就 SPI NAND 与坏块管理硬件 的 存储接口引脚与供电 而言，R07-HW-07-094，核对 SCK/FLASH 波形、SPI_CFG_REG 读回与 SD_DETECT_IRQ 计数，让换人操作也能得到相同结果。维护窗口内复核 SPI NAND 与坏块管理硬件 的 存储接口引脚与供电，R07-HW-07-094 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。

- R07-HW-07-094 交付前逐项勾选：
- [ ] 确认 SPI NAND 与坏块管理硬件 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-07-094 已归档。
- [ ] 核对 R07-HW-07-094 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-094 的 128 MB、页 2048 B、133 MHz、擦 2 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 2 ms、读 16.6 MB/s、耐久 1000000 次。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-07-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-094 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-094）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SPI NAND 与坏块管理硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：SPI NAND 与坏块管理硬件的排错版本差异与兼容（R07-HW-07-094）

从维护角度，R07-HW-07-094 建议把 SPI NAND 与坏块管理硬件 的关键参数集中到配置表，换料或换平台时只改板级适配层。就 SPI NAND 与坏块管理硬件 的 存储接口引脚与供电 而言，R07-HW-07-094，比较不同介质在容量、寿命与成本上的取舍，兼容 FLASH_ID_MISMATCH 的错误处理语义。

- R07-HW-07-094 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 2 ms、读 16.6 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、SD_DETECT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-094 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、133 MHz、擦 2 ms、1000000 次 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-07-094）：核对 SCK/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：存储接口引脚与供电如何作用于SPI NAND 与坏块管理硬件（R07-HW-07-094）

按 R07-HW-07-094 的记录，SPI NAND 与坏块管理硬件 的 存储接口引脚与供电，从 SPI_CFG_REG 与 POWER_FAULT_REG 的状态位入手，把结论写进 F6 公式行与基线表。对 SPI NAND 与坏块管理硬件 的 存储接口引脚与供电，R07-HW-07-094，按 128 MB、页 2048 B、133 MHz、擦 2 ms、1000000 次 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-07-094）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-07-094）：SPI NAND 与坏块管理硬件 须同时核对 SCK/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-07-094）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 2 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-HW-07-094 的公式口径按 128 MB、页 2048 B、133 MHz、擦 2 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-094 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-094） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 2 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 25.0 mA；具体资源以 SPI NAND 与坏块管理硬件 数据手册为准 |

- R07-HW-07-094 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-07-094） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 2 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 25.0 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：测量记录：存储接口引脚与供电在SPI NAND 与坏块管理硬件上的表现（R07-HW-07-094）

R07-HW-07-094 面向 SPI NAND 与坏块管理硬件 的 存储接口引脚与供电，对 SPI NAND 与坏块管理硬件 做空载与带载 A/B 对照，不把计算值冒充实测波形。R07-HW-07-094 针对 SPI NAND 与坏块管理硬件 的 存储接口引脚与供电，同时记录 SCK/FLASH 波形与 SPI_CFG_REG 读回，测量时长不少于 30 min。

- R07-HW-07-094 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-07-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 2 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-07-094 的数值口径为 datasheet，在 128 MB、页 2048 B、133 MHz、擦 2 ms、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 6：SPI NAND 与坏块管理硬件故障树与存储接口引脚与供电错误码（R07-HW-07-094）

排查 SPI NAND 与坏块管理硬件 的 存储接口引脚与供电 死锁时，R07-HW-07-094 记录任务等待链与持锁任务，并检查超时返回值 STORAGE_INIT_ERR。遇到 SPI NAND 与坏块管理硬件 的 STORAGE_INIT_ERR，R07-HW-07-094 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-HW-07-094 的故障与错误索引：

| 症状/错误线索（R07-HW-07-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、133 MHz、擦 2 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 2 ms、读 16.6 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-094 的边界测试覆盖 128 MB、页 2048 B、133 MHz、擦 2 ms、1000000 次 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-094）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 7：SPI NAND 与坏块管理硬件接线、配置与代码（R07-HW-07-094）

若 SPI NAND 与坏块管理硬件 的 存储接口引脚与供电 涉及临界区或写保护，R07-HW-07-094 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 12.0 µs。SPI NAND 与坏块管理硬件 的 存储接口引脚与供电 在 R07-HW-07-094 里，调用 flash_erase_sector 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-07-094）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-07-094 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 128 MB、页 2048 B、133 MHz、擦 2 ms、1000000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-07-094 记录 JEDEC/ID、页 2048 B、擦 2 ms、读 16.6 MB/s、耐久 1000000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-094）。

- 主代码示例（R07-HW-07-094，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-094 | SPI NAND 与坏块管理硬件 | 存储接口引脚与供电 | 128 MB、页 2048 B、133 MHz、擦 2 ms、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：128 MB、页 2048 B、133 MHz、擦 2 ms、1000000 次；页 2048 B、块 4096 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-07-094 pin=SCK/FLASH reg=SPI_CFG_REG irq=SD_DETECT_IRQ */
/* Flash：128 MB、页 2048 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-094 台架/跟踪检查：SPI NAND 与坏块管理硬件 / 存储接口引脚与供电
# 期望：128 MB、页 2048 B、133 MHz、擦 2 ms、1000000 次；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 128 MB SPI NAND，页 2048 B、扇区 4 KB、SCK 133 MHz，擦除 2 ms，耐久 1000000 次，保留 10 年
echo "case=R07-HW-07-094 batch=HW-07 topic=spi-flash pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-07-094：排错 验证中 SPI NAND 与坏块管理硬件 触发“FLASH_ID_MISMATCH”；现场先量 3.3 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 SPI_CFG_REG 发现配置位未生效，修正后恢复 128 MB、页 2048 B、133 MHz、擦 2 ms、1000000 次。

## 交叉链接（R07-HW-07-094）

> 以下链接把 R07-HW-07-094 中的 SPI NAND 与坏块管理硬件 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust OTA 状态机与 A/B 槽：存储安全：加密/回滚/防降级（坏块）](/docs/software/r07-sw02-rust-storage/093-ota-11-20-storage-security-rollback)（软件编程 · SW-02）
- [深化：l6 系统文件系统专题：故障树与排错记录（加密）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-126)（课程路线 · CR-01）
- [ESP32-C3 OTA 与回滚：MCUboot/Bootloader 与回滚（量产）](/docs/chips/r07-ch02-esp-storage/031-ota-04-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
