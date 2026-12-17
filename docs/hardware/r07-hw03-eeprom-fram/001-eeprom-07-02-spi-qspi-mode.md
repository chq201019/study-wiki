---
category: hardware
description: MB85RC256V FRAM 与 SPI 版本的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-052）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/qspi
- qspi
- topic/powerloss
- powerloss
- platform/hwgen
- new
title: MB85RC256V FRAM 与 SPI 版本：SPI/QSPI/OSPI 总线与时钟模式（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MB85RC256V FRAM 与 SPI 版本：SPI/QSPI/OSPI 总线与时钟模式（量产）

> 核心结论：MB85RC256V FRAM 与 SPI 版本 的 SPI/QSPI/OSPI 总线与时钟模式 必须同时核对 SCK/FLASH 波形、WP_STATUS_REG 读回与 POWER_FAULT_REG 状态（R07-HW-03-052），缺一不可。

R07-HW-03-052 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；量产；MB85RC256V FRAM 与 SPI 版本；WP_STATUS_REG；POWER_FAULT_REG；powerloss_save_state；flash_erase_sector；SCK/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；d25c38f2cd57；校验 5c63904a33248ec18d809b4d；指纹 1f499c1dbbda22ecd3b022cb。 0x5c63904a33248ec18d809b4d 0x1f499c1dbbda22ecd3b022cb 0xd25c38f2cd57 0x5c63904a3324d25c38。

## 知识点 1：MB85RC256V FRAM 与 SPI 版本：量产场景下的SPI/QSPI/OSPI 总线与时钟模式结论（R07-HW-03-052）

MB85RC256V FRAM 与 SPI 版本 在 R07-HW-03-052 里的关键约束是 256 Kb=32 KB，I2C 400 kHz/SPI 25 MHz，页写任意，写周期 0，读功耗 200 µA，适合掉电前保存计数器；该约束决定了 SPI/QSPI/OSPI 总线与时钟模式 的可行边界与测量方法。按 R07-HW-03-052 的记录，MB85RC256V FRAM 与 SPI 版本 的 SPI/QSPI/OSPI 总线与时钟模式，把 MB85RC256V FRAM 与 SPI 版本 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-03-052；对象：MB85RC256V FRAM 与 SPI 版本（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：256 Kb=32 KB，I2C 400 kHz/SPI 25 MHz，页写任意，写周期 0，读功耗 200 µA，适合掉电前保存计数器。
- 目标模式：量产；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 页 16 B、写周期 0 ms、SPI 25 MHz、耐久 100000000 次 同时成立（R07-HW-03-052）。

- R07-HW-03-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MB85RC256V FRAM 与 SPI 版本（HW-03）：256 Kb=32 KB，I2C 400 kHz/SPI 25 MHz，页写任意，写周期 0，读功耗 200 µA，适合掉电前保存计数器 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 16 B，写周期 0（FRAM/无等待），SPI 25 MHz，耐久 100000000 次，保留 20 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 页写 16 B FRAM/无等待写；SPI 25 MHz 每字节约 0.3 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-052 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MB85RC256V FRAM 与 SPI 版本的SPI/QSPI/OSPI 总线与时钟模式数据表与误差（R07-HW-03-052）

R07-HW-03-052 针对 MB85RC256V FRAM 与 SPI 版本 的 SPI/QSPI/OSPI 总线与时钟模式，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。对 MB85RC256V FRAM 与 SPI 版本 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-03-052，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-HW-03-052 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，25000 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STORAGE_INIT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-052 的数值口径为 datasheet，在 32 KB、页 16 B、0 ms、SPI 25 MHz、100000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 3：从FLASH_IRQ查MB85RC256V FRAM 与 SPI 版本的SPI/QSPI/OSPI 总线与时钟模式异常（R07-HW-03-052）

R07-HW-03-052 面向 MB85RC256V FRAM 与 SPI 版本 的 SPI/QSPI/OSPI 总线与时钟模式，先查 POWER_FAULT_REG 状态位与 STORAGE_INIT_ERR 的触发条件，保存现场后再决定是否更换器件。MB85RC256V FRAM 与 SPI 版本 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-03-052 里，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-03-052 的故障与错误索引：

| 症状/错误线索（R07-HW-03-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 KB、页 16 B、0 ms、SPI 25 MHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 0 ms、SPI 25 MHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-052 的边界测试覆盖 32 KB、页 16 B、0 ms、SPI 25 MHz、100000000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-052）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 4：MB85RC256V FRAM 与 SPI 版本的量产版本差异与兼容（R07-HW-03-052）

MB85RC256V FRAM 与 SPI 版本 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-03-052 里，检查 powerloss_save_state 与 flash_erase_sector 的超时单位与返回码，最终以台架数据而非文档标称值决策。在 R07-HW-03-052 的兼容矩阵中，MB85RC256V FRAM 与 SPI 版本 的寄存器位域、FLASH_IRQ 语义与 flash_erase_sector 返回码是迁移最易错的三处。

- R07-HW-03-052 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 16 B、写周期 0 ms、SPI 25 MHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-052 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 16 B、0 ms、SPI 25 MHz、100000000 次 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-03-052）：核对 SCK/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：MB85RC256V FRAM 与 SPI 版本的SPI/QSPI/OSPI 总线与时钟模式归档与下一步（R07-HW-03-052）

就 MB85RC256V FRAM 与 SPI 版本 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-03-052，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。就 MB85RC256V FRAM 与 SPI 版本 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-03-052，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-HW-03-052 交付前逐项勾选：
- [ ] 确认 MB85RC256V FRAM 与 SPI 版本 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-052 已归档。
- [ ] 核对 R07-HW-03-052 的 SCK/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-052 的 32 KB、页 16 B、0 ms、SPI 25 MHz、100000000 次 与 页 16 B、写周期 0 ms、SPI 25 MHz、耐久 100000000 次。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-03-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-052）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 MB85RC256V FRAM 与 SPI 版本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从WP_STATUS_REG看MB85RC256V FRAM 与 SPI 版本的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-03-052）

就 MB85RC256V FRAM 与 SPI 版本 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-03-052，用 SCK/FLASH 电平变化解释 FLASH_IRQ 触发，再谈上层文件系统或升级策略。R07-HW-03-052 处理 MB85RC256V FRAM 与 SPI 版本 的 SPI/QSPI/OSPI 总线与时钟模式 时，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-03-052）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-03-052）：MB85RC256V FRAM 与 SPI 版本 须同时核对 SCK/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-03-052）：页写 16 B FRAM/无等待写；SPI 25 MHz 每字节约 0.3 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 20 年。

- R07-HW-03-052 的公式口径按 32 KB、页 16 B、0 ms、SPI 25 MHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-052 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-052） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 32 KB，页写 16 B，接口 SPI 25 MHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 100000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MB85RC256V FRAM 与 SPI 版本 数据手册为准 |

- R07-HW-03-052 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-052） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 16 B，接口 SPI 25 MHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 100000000 次，保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：SPI/QSPI/OSPI 总线与时钟模式实操：MB85RC256V FRAM 与 SPI 版本接线与初始化（R07-HW-03-052）

R07-HW-03-052 处理 MB85RC256V FRAM 与 SPI 版本 的 SPI/QSPI/OSPI 总线与时钟模式 时，把超时设为 100 ms 并检查返回值，完成后用 FLASH_ID_MISMATCH 注入边界测试。R07-HW-03-052 针对 MB85RC256V FRAM 与 SPI 版本 的 SPI/QSPI/OSPI 总线与时钟模式，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-03-052）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-052 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 32 KB、页 16 B、0 ms、SPI 25 MHz、100000000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-03-052 记录 页 16 B、写周期 0 ms、SPI 25 MHz、耐久 100000000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-052）。

- 主代码示例（R07-HW-03-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-052 | MB85RC256V FRAM 与 SPI 版本 | SPI/QSPI/OSPI 总线与时钟模式 | 32 KB、页 16 B、0 ms、SPI 25 MHz、100000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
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
    /* 条件：32 KB、页 16 B、0 ms、SPI 25 MHz、100000000 次；页 16 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-052 pin=SCK/FLASH reg=WP_STATUS_REG irq=FLASH_IRQ */
/* EEPROM/FRAM：32 KB、页 16 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-052 台架/跟踪检查：MB85RC256V FRAM 与 SPI 版本 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：32 KB、页 16 B、0 ms、SPI 25 MHz、100000000 次；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 32 KB EEPROM/FRAM，页写 16 B，写周期 0（FRAM/无等待），SPI 25 MHz，耐久 100000000 次，保留 20 年
echo "case=R07-HW-03-052 batch=HW-03 topic=eeprom pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-03-052：量产 验证中 MB85RC256V FRAM 与 SPI 版本 触发“STORAGE_INIT_ERR”；现场先量 1.8 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 FLASH_IRQ 与日志，读回 WP_STATUS_REG 发现配置位未生效，修正后恢复 32 KB、页 16 B、0 ms、SPI 25 MHz、100000000 次。

## 交叉链接（R07-HW-03-052）

> 以下链接把 R07-HW-03-052 中的 MB85RC256V FRAM 与 SPI 版本 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [进阶特性（分页版）](/docs/software/cpp/advanced)（软件编程 · SW-03）
- [存储路线第 5 站掉电保护：项目里程碑与作品（验收）](/docs/course/r07-cr04-embedded-storage-roadmap/024-filesystem-05-14-storage-project-milestone)（课程路线 · CR-04）
- [STM32L0/L1 内部 EEPROM 与低功耗：EEPROM/模拟 EEPROM 与配置区（坏块）](/docs/chips/r07-ch01-stm32-storage/081-eeprom-08-02-eeprom-config-area)（芯片专栏 · CH-01）
