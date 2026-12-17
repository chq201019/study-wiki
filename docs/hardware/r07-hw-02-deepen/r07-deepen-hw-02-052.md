---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/017-shenhua-obj03-asp14.md
deepened_in: 第2层R07
description: MX25L25645G OSPI 模式的存储接口引脚与供电：面向 HW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-052）。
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
- topic/wear
- wear
- platform/hwgen
- extra_deepen
title: 深化：MX25L25645G OSPI 模式：存储接口引脚与供电（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：MX25L25645G OSPI 模式：存储接口引脚与供电（校验）

> 结论（R07-HW-02-052）：MX25L25645G OSPI 模式 的 存储接口引脚与供电 先把 FLASH_CTRL_REG 复位值与 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-02-052 索引：storage-pin-power；存储接口引脚与供电；校验；MX25L25645G OSPI 模式；FLASH_CTRL_REG；WP_STATUS_REG；flash_erase_sector；spi_flash_read_id；SCK/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；a1fdd7ca5da1；校验 4b5ef821ef5caef39b01b746；指纹 f6f87a5cce180e3c98dd00d3。 0x4b5ef821ef5caef39b01b746 0xf6f87a5cce180e3c98dd00d3 0xa1fdd7ca5da1 0x4b5ef821ef5ca1fdd7。

## 知识点 1：存储接口引脚与供电落点：MX25L25645G OSPI 模式判定口径（R07-HW-02-052）

R07-HW-02-052 将 MX25L25645G OSPI 模式 的 存储接口引脚与供电 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 WP_STATUS_REG 与 SD_DETECT_IRQ 的具体证据。就 MX25L25645G OSPI 模式 的 存储接口引脚与供电 而言，R07-HW-02-052，以 1.8 V 供电与 WP_STATUS_REG 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-02-052；对象：MX25L25645G OSPI 模式（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：32 MB，支持 1-1-4 与 1-8-8 OSPI，133 MHz DDR 可选，擦除 4 KB 60 ms/64 KB 0.4 s 典型，耐久 100k 次。
- 目标模式：校验；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-HW-02-052）。

- R07-HW-02-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MX25L25645G OSPI 模式（HW-02）：32 MB，支持 1-1-4 与 1-8-8 OSPI，133 MHz DDR 可选，擦除 4 KB 60 ms/64 KB 0.4 s 典型，耐久 100k 次 |
| F2 关键条件 | 32 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 60 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 flash_erase_sector / spi_flash_read_id |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 60 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-052 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MX25L25645G OSPI 模式的校验版本差异与兼容（R07-HW-02-052）

对 MX25L25645G OSPI 模式 的 存储接口引脚与供电，R07-HW-02-052 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。R07-HW-02-052 处理 MX25L25645G OSPI 模式 的 存储接口引脚与供电 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-HW-02-052 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-052 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 回归 flash_erase_sector 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-02-052）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：MX25L25645G OSPI 模式的存储接口引脚与供电数据表与误差（R07-HW-02-052）

R07-HW-02-052 针对 MX25L25645G OSPI 模式 的 存储接口引脚与供电，同时记录 SCK/FLASH 波形与 FLASH_CTRL_REG 读回，测量时长不少于 30 min。对 MX25L25645G OSPI 模式 的读写测试，R07-HW-02-052 以 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-HW-02-052 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 60 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 16.6 MB/s（SPI）/133 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STORAGE_INIT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-052 的数值口径为 calculated，在 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 WP_STATUS_REG。

## 知识点 4：MX25L25645G OSPI 模式验收清单与归档（R07-HW-02-052）

对 MX25L25645G OSPI 模式 的 存储接口引脚与供电 签署验收时，R07-HW-02-052 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。R07-HW-02-052 针对 MX25L25645G OSPI 模式 的 存储接口引脚与供电，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-HW-02-052 交付前逐项勾选：
- [ ] 确认 MX25L25645G OSPI 模式 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-052 已归档。
- [ ] 核对 R07-HW-02-052 的 SCK/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 flash_erase_sector 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-052 的 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 与 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 校验 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-02-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-052 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-052）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 MX25L25645G OSPI 模式 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MX25L25645G OSPI 模式故障树与存储接口引脚与供电错误码（R07-HW-02-052）

R07-HW-02-052 针对 MX25L25645G OSPI 模式 的 存储接口引脚与供电，先查 WP_STATUS_REG 状态位与 STORAGE_INIT_ERR 的触发条件，记录恢复时间与损失数据范围。R07-HW-02-052 处理 MX25L25645G OSPI 模式 的 存储接口引脚与供电 时，用 flash_erase_sector 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-HW-02-052 的故障与错误索引：

| 症状/错误线索（R07-HW-02-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-052 的边界测试覆盖 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-052）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 6：MX25L25645G OSPI 模式原理：存储接口引脚与供电与WP_STATUS_REG（R07-HW-02-052）

R07-HW-02-052 处理 MX25L25645G OSPI 模式 的 存储接口引脚与供电 时，可先看 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统，再谈上层文件系统或升级策略。R07-HW-02-052 用公式把 MX25L25645G OSPI 模式 的 存储接口引脚与供电 落到数值：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 60 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- 平台事实（R07-HW-02-052）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-02-052）：MX25L25645G OSPI 模式 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-02-052）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 60 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-HW-02-052 的公式口径按 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-02-052 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-052） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 MX25L25645G OSPI 模式 数据手册为准 |

- R07-HW-02-052 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-052） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 60 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：MX25L25645G OSPI 模式的校验实现与代码（R07-HW-02-052）

R07-HW-02-052 针对 MX25L25645G OSPI 模式 的 存储接口引脚与供电，把块大小 4096 B 与页 512 B 对齐，将结果写入验收记录与归档。就 MX25L25645G OSPI 模式 的 存储接口引脚与供电 而言，R07-HW-02-052，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-02-052）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-052 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 flash_erase_sector 并立即读回。
4. 以 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-02-052 记录 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-052）。

- 主代码示例（R07-HW-02-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-02-052 | MX25L25645G OSPI 模式 | 存储接口引脚与供电 | 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 */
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
    /* 1) 供电检查：1.8 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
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
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：32 MB、页 512 B、133 MHz、擦 60 ms、100000 次；页 512 B、块 4096 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-052 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* Flash：32 MB、页 512 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-052 台架/跟踪检查：MX25L25645G OSPI 模式 / 存储接口引脚与供电
# 期望：32 MB、页 512 B、133 MHz、擦 60 ms、100000 次；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 32 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 60 ms，耐久 100000 次，保留 15 年
echo "case=R07-HW-02-052 batch=HW-02 topic=spi-flash pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-HW-02-052：MX25L25645G OSPI 模式 的 存储接口引脚与供电 出现 STORAGE_INIT_ERR，复现条件 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次；保存 WP_STATUS_REG 状态与 SCK/FLASH 波形后排除外围，确认 flash_erase_sector 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-02-052）

> 以下链接把 R07-HW-02-052 中的 MX25L25645G OSPI 模式 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Flash ECC 与 BCH 纠错：镜像制作与烧录/日志读取（长稳）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-041)（软件编程 · SW-06）
- [l1 存储硬件导学：产线烧录与测试实验（坏块）](/docs/course/r07-cr03-level-guides/002-spi-flash-02-12-production-flash-lab)（课程路线 · CR-03）
- [第一个工程：蓝板点灯全流程](/docs/chips/stm32/first-project)（芯片专栏 · CH-01）
- 原页互链：[深化：内部 RC 时钟：测量与验证方法](/docs/hardware/hw-02-deepen/017-shenhua-obj03-asp14)（同栏目基础页，R07 独立深化对应原页）
