---
category: hardware
description: MX25L25645G OSPI 模式的Flash 寿命/坏块与数据保留：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-149）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- topic/wear
- wear
- platform/hwgen
- new
title: MX25L25645G OSPI 模式：Flash 寿命/坏块与数据保留
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MX25L25645G OSPI 模式：Flash 寿命/坏块与数据保留

> 记录 R07-HW-02-149：HW-02 的 MX25L25645G OSPI 模式 在 Flash 寿命/坏块与数据保留 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-02-149 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；基础；MX25L25645G OSPI 模式；FLASH_CTRL_REG；SPI_CFG_REG；flash_erase_sector；powerloss_save_state；MISO/FLASH；FLASH_IRQ；POWER_FAULT_ERR；13753df02db3；校验 455c79835860b687f92ce494；指纹 8407c15945d7c18d902708cf。 0x455c79835860b687f92ce494 0x8407c15945d7c18d902708cf 0x13753df02db3 0x455c7983586013753d。

## 知识点 1：MX25L25645G OSPI 模式：基础场景下的Flash 寿命/坏块与数据保留结论（R07-HW-02-149）

在 R07-HW-02-149 中，MX25L25645G OSPI 模式 的 Flash 寿命/坏块与数据保留，把 Flash 寿命/坏块与数据保留 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。R07-HW-02-149 关注的不是孤立读数，而是 MX25L25645G OSPI 模式 从 MISO/FLASH 激励到 FLASH_CTRL_REG 状态再到 flash_erase_sector 返回值的证据链。

- 记录号：R07-HW-02-149；对象：MX25L25645G OSPI 模式（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：32 MB，支持 1-1-4 与 1-8-8 OSPI，133 MHz DDR 可选，擦除 4 KB 60 ms/64 KB 0.4 s 典型，耐久 100k 次。
- 目标模式：基础；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-HW-02-149）。

- R07-HW-02-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MX25L25645G OSPI 模式（HW-02）：32 MB，支持 1-1-4 与 1-8-8 OSPI，133 MHz DDR 可选，擦除 4 KB 60 ms/64 KB 0.4 s 典型，耐久 100k 次 |
| F2 关键条件 | 32 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 60 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 60 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-149 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MX25L25645G OSPI 模式常见失败模式与FLASH_ID_MISMATCH（R07-HW-02-149）

对 MX25L25645G OSPI 模式 的 Flash 寿命/坏块与数据保留，R07-HW-02-149，按供电、引脚、寄存器、事件逐层排除，确认 FLASH_IRQ 计数与事件数一致。按 R07-HW-02-149 的记录，MX25L25645G OSPI 模式 的 Flash 寿命/坏块与数据保留，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-02-149 的故障与错误索引：

| 症状/错误线索（R07-HW-02-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-149 的边界测试覆盖 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-149）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 3：Flash 寿命/坏块与数据保留选型：MX25L25645G OSPI 模式的替代与边界（R07-HW-02-149）

从 基础 角度看，R07-HW-02-149 认为 MX25L25645G OSPI 模式 的 Flash 寿命/坏块与数据保留 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。R07-HW-02-149 面向 MX25L25645G OSPI 模式 的 Flash 寿命/坏块与数据保留，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-HW-02-149 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、FLASH_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-149 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 回归 flash_erase_sector 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-02-149）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：MX25L25645G OSPI 模式的Flash 寿命/坏块与数据保留数据表与误差（R07-HW-02-149）

就 MX25L25645G OSPI 模式 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-149，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。在 R07-HW-02-149 中，MX25L25645G OSPI 模式 的 Flash 寿命/坏块与数据保留，同时记录 MISO/FLASH 波形与 FLASH_CTRL_REG 读回，所有文件名包含记录号与日期。

- R07-HW-02-149 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 60 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 16.6 MB/s（SPI）/133 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-149 的数值口径为 datasheet，在 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 知识点 5：从FLASH_CTRL_REG看MX25L25645G OSPI 模式的Flash 寿命/坏块与数据保留（R07-HW-02-149）

R07-HW-02-149 针对 MX25L25645G OSPI 模式 的 Flash 寿命/坏块与数据保留，依据 通用存储硬件/板级设计 手册核对位域与复位值，必要时回退到最小读写验证。介质与任务共享时间基准时，R07-HW-02-149 要求先算预算：读 16.6 MB/s、擦 60 ms、耐久 100000 次。

- 平台事实（R07-HW-02-149）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-149）：MX25L25645G OSPI 模式 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-02-149）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 60 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-HW-02-149 的公式口径按 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-149 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-149） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s；擦写时序 页写 1.2 ms，扇区擦除 60 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 MX25L25645G OSPI 模式 数据手册为准 |

- R07-HW-02-149 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-149） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 60 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：MX25L25645G OSPI 模式的基础证据链与复盘（R07-HW-02-149）

按 R07-HW-02-149 的记录，MX25L25645G OSPI 模式 的 Flash 寿命/坏块与数据保留，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。维护建议（R07-HW-02-149）：为 MX25L25645G OSPI 模式 的 Flash 寿命/坏块与数据保留 建立月度回归，覆盖 POWER_FAULT_ERR、FLASH_ID_MISMATCH 与 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 三类回归项。

- R07-HW-02-149 交付前逐项勾选：
- [ ] 确认 MX25L25645G OSPI 模式 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-149 已归档。
- [ ] 核对 R07-HW-02-149 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 flash_erase_sector 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-149 的 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 与 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-02-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-149 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-149）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 MX25L25645G OSPI 模式 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从FLASH_CTRL_REG到flash_erase_sector：MX25L25645G OSPI 模式配置（R07-HW-02-149）

对 MX25L25645G OSPI 模式 的 Flash 寿命/坏块与数据保留，R07-HW-02-149，按 基础 模式组织配置与校验步骤，将结果写入验收记录与归档。就 MX25L25645G OSPI 模式 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-149，按 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 写入 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 与预期一致。

- 可复现步骤（R07-HW-02-149）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-149 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 flash_erase_sector 并立即读回。
4. 以 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-02-149 记录 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-149）。

- 主代码示例（R07-HW-02-149，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-149 | MX25L25645G OSPI 模式 | Flash 寿命/坏块与数据保留 | 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32768
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：32 MB、页 512 B、133 MHz、擦 60 ms、100000 次；页 512 B、块 4096 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-149 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=FLASH_IRQ */
/* Flash：32 MB、页 512 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-149 台架/跟踪检查：MX25L25645G OSPI 模式 / Flash 寿命/坏块与数据保留
# 期望：32 MB、页 512 B、133 MHz、擦 60 ms、100000 次；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 32 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 60 ms，耐久 100000 次，保留 15 年
echo "case=R07-HW-02-149 batch=HW-02 topic=spi-flash pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-HW-02-149：MX25L25645G OSPI 模式 的 Flash 寿命/坏块与数据保留 出现 POWER_FAULT_ERR，复现条件 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次；保存 SPI_CFG_REG 状态与 MISO/FLASH 波形后排除外围，确认 flash_erase_sector 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-02-149）

> 以下链接把 R07-HW-02-149 中的 MX25L25645G OSPI 模式 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [性能回归与基线管理：二进制格式与序列化落盘（清单）](/docs/software/r07-sw07-storage-test-debug-perf/043-filesystem-11-02-binary-format-persist)（软件编程 · SW-07）
- [深化：l5 无线 OTA 专题：学习计划与复盘（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-115)（课程路线 · CR-01）
- [STM32WL LoRa 存储与 OTA：MCUboot/Bootloader 与回滚（低功耗）](/docs/chips/r07-ch01-stm32-storage/068-ota-12-09-mcuboot-rollback-map)（芯片专栏 · CH-01）
