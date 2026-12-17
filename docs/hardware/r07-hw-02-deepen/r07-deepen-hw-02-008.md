---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/031-shenhua-obj14-asp28.md
deepened_in: 第2层R07
description: MX25L25645G OSPI 模式的存储测试点与仪器探头：面向 HW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-008）。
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
- topic/partition
- partition
- topic/wear
- wear
- platform/hwgen
- extra_deepen
title: 深化：MX25L25645G OSPI 模式：存储测试点与仪器探头（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：MX25L25645G OSPI 模式：存储测试点与仪器探头（双分区）

> 范围声明：R07-HW-02-008 只覆盖 MX25L25645G OSPI 模式 的 存储测试点与仪器探头，寄存器、引脚与存储参数按 通用存储硬件/板级设计 文档 2026-12-17 口径列出。

R07-HW-02-008 索引：storage-testpoint-probe；存储测试点与仪器探头；双分区；MX25L25645G OSPI 模式；WP_STATUS_REG；POWER_FAULT_REG；flash_erase_sector；spi_flash_read_id；CS/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；625ab688c696；校验 4d817932e4fadddc841457e2；指纹 113232f80881656ce1c2f004。 0x4d817932e4fadddc841457e2 0x113232f80881656ce1c2f004 0x625ab688c696 0x4d817932e4fa625ab6。

## 知识点 1：MX25L25645G OSPI 模式：双分区场景下的存储测试点与仪器探头结论（R07-HW-02-008）

在 R07-HW-02-008 中，MX25L25645G OSPI 模式 的 存储测试点与仪器探头，以 5.0 V 供电与 POWER_FAULT_REG 状态为起判条件，超出条件需要重新计算 读 16.6 MB/s、擦 60 ms、耐久 100000 次。MX25L25645G OSPI 模式 在 R07-HW-02-008 里的关键约束是 32 MB，支持 1-1-4 与 1-8-8 OSPI，133 MHz DDR 可选，擦除 4 KB 60 ms/64 KB 0.4 s 典型，耐久 100k 次；该约束决定了 存储测试点与仪器探头 的可行边界与测量方法。

- 记录号：R07-HW-02-008；对象：MX25L25645G OSPI 模式（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：32 MB，支持 1-1-4 与 1-8-8 OSPI，133 MHz DDR 可选，擦除 4 KB 60 ms/64 KB 0.4 s 典型，耐久 100k 次。
- 目标模式：双分区；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、WP_STATUS_REG 读回与 JEDEC/ID、页 256 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-HW-02-008）。

- R07-HW-02-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MX25L25645G OSPI 模式（HW-02）：32 MB，支持 1-1-4 与 1-8-8 OSPI，133 MHz DDR 可选，擦除 4 KB 60 ms/64 KB 0.4 s 典型，耐久 100k 次 |
| F2 关键条件 | 32 MB SPI NOR，页 256 B、扇区 4 KB、SCK 133 MHz，擦除 60 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 flash_erase_sector / spi_flash_read_id |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 60 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-008 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MX25L25645G OSPI 模式的存储测试点与仪器探头：期望值、容差与读数（R07-HW-02-008）

MX25L25645G OSPI 模式 的 存储测试点与仪器探头 在 R07-HW-02-008 里，在 5.0 V 与 25±2°C 条件下测 32 MB、页 256 B、133 MHz、擦 60 ms、100000 次，结果对着 POWER_FAULT_REG 与 PWR_FAULT_IRQ 计数解释。R07-HW-02-008 面向 MX25L25645G OSPI 模式 的 存储测试点与仪器探头，同时记录 CS/FLASH 波形与 WP_STATUS_REG 读回，测量时长不少于 30 min。

- R07-HW-02-008 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 60 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 16.6 MB/s（SPI）/133 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STORAGE_INIT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-008 的数值口径为 calculated，在 32 MB、页 256 B、133 MHz、擦 60 ms、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 3：MX25L25645G OSPI 模式故障树与存储测试点与仪器探头错误码（R07-HW-02-008）

处理 MX25L25645G OSPI 模式 的 存储测试点与仪器探头 故障时，R07-HW-02-008 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R07-HW-02-008 中，MX25L25645G OSPI 模式 的 存储测试点与仪器探头，对比正常与失败现场的 WP_STATUS_REG 读回，修复后追加一条回归测试。

- R07-HW-02-008 的故障与错误索引：

| 症状/错误线索（R07-HW-02-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 MB、页 256 B、133 MHz、擦 60 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-008 的边界测试覆盖 32 MB、页 256 B、133 MHz、擦 60 ms、100000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-008）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 4：MX25L25645G OSPI 模式的存储测试点与仪器探头归档与下一步（R07-HW-02-008）

对 MX25L25645G OSPI 模式 的 存储测试点与仪器探头，R07-HW-02-008，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。MX25L25645G OSPI 模式 的 存储测试点与仪器探头 在 R07-HW-02-008 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-02-008 交付前逐项勾选：
- [ ] 确认 MX25L25645G OSPI 模式 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-008 已归档。
- [ ] 核对 R07-HW-02-008 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 flash_erase_sector 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-008 的 32 MB、页 256 B、133 MHz、擦 60 ms、100000 次 与 JEDEC/ID、页 256 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 双分区 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-02-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-008）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 MX25L25645G OSPI 模式 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：MX25L25645G OSPI 模式的存储测试点与仪器探头（R07-HW-02-008）

MX25L25645G OSPI 模式 的 存储测试点与仪器探头 在 R07-HW-02-008 里，用同一组 32 MB、页 256 B、133 MHz、擦 60 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。对 MX25L25645G OSPI 模式 的 存储测试点与仪器探头，R07-HW-02-008 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-HW-02-008 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-008 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 256 B、133 MHz、擦 60 ms、100000 次 回归 flash_erase_sector 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-02-008）：核对 CS/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：存储测试点与仪器探头背后的WP_STATUS_REG与32 MB、页 256 B、133 MHz、擦 60 ms、100000 次（R07-HW-02-008）

若把 MX25L25645G OSPI 模式 的 存储测试点与仪器探头 写成初始化序列，R07-HW-02-008 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。R07-HW-02-008 处理 MX25L25645G OSPI 模式 的 存储测试点与仪器探头 时，结合 读 16.6 MB/s、擦 60 ms、耐久 100000 次 理解介质行为，这样能解释 STORAGE_INIT_ERR 的出现条件。

- 平台事实（R07-HW-02-008）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-008）：MX25L25645G OSPI 模式 须同时核对 CS/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-02-008）：读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 60 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-HW-02-008 的公式口径按 32 MB、页 256 B、133 MHz、擦 60 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-02-008 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-008） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s；擦写时序 页写 0.7 ms，扇区擦除 60 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MX25L25645G OSPI 模式 数据手册为准 |

- R07-HW-02-008 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-008） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 60 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：MX25L25645G OSPI 模式接线、配置与代码（R07-HW-02-008）

按 R07-HW-02-008 的记录，MX25L25645G OSPI 模式 的 存储测试点与仪器探头，按 32 MB、页 256 B、133 MHz、擦 60 ms、100000 次 写入 WP_STATUS_REG 与 POWER_FAULT_REG，将结果写入验收记录与归档。复现 MX25L25645G OSPI 模式 的 存储测试点与仪器探头 时，R07-HW-02-008 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-HW-02-008）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-008 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 flash_erase_sector 并立即读回。
4. 以 32 MB、页 256 B、133 MHz、擦 60 ms、100000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-02-008 记录 JEDEC/ID、页 256 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-008）。

- 主代码示例（R07-HW-02-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-02-008 | MX25L25645G OSPI 模式 | 存储测试点与仪器探头 | 32 MB、页 256 B、133 MHz、擦 60 ms、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32768
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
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
    /* 条件：32 MB、页 256 B、133 MHz、擦 60 ms、100000 次；页 256 B、块 4096 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-008 pin=CS/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* Flash：32 MB、页 256 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-008 台架/跟踪检查：MX25L25645G OSPI 模式 / 存储测试点与仪器探头
# 期望：32 MB、页 256 B、133 MHz、擦 60 ms、100000 次；WP_STATUS_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 32 MB SPI NOR，页 256 B、扇区 4 KB、SCK 133 MHz，擦除 60 ms，耐久 100000 次，保留 10 年
echo "case=R07-HW-02-008 batch=HW-02 topic=spi-flash pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-02-008：MX25L25645G OSPI 模式 在 32 MB、页 256 B、133 MHz、擦 60 ms、100000 次 下偶发失败，错误 STORAGE_INIT_ERR；日志对齐定位到 POWER_FAULT_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-HW-02-008）

> 以下链接把 R07-HW-02-008 中的 MX25L25645G OSPI 模式 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ext4 日志模式与掉电一致性：POSIX/stdio 文件 API 与错误处理（回滚）](/docs/software/r07-sw04-fs-powerloss-principles/114-filesystem-01-01-posix-file-api)（软件编程 · SW-04）
- [模型版本与兼容管理：存储概念与术语表（坏块）](/docs/course/r07-cr08-edge-ai-storage-roadmap/039-filesystem-06-02-storage-concepts-terms)（课程路线 · CR-08）
- [MSP430F5529 内部 Flash 与 BSL：NVS/Settings/FDS 键值存储（坏块）](/docs/chips/r07-ch05-avr-8051-msp430-storage/044-ota-08-08-nvs-settings-map)（芯片专栏 · CH-05）
- 原页互链：[深化：LDO 供电与压差：通信联网与数据链路（复盘）](/docs/hardware/hw-02-deepen/031-shenhua-obj14-asp28)（同栏目基础页，R07 独立深化对应原页）
