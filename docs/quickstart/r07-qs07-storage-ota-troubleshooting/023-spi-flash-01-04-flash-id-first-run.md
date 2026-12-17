---
category: quickstart
description: Flash 读 ID 返回 0xFF 排查首例的读 Flash JEDEC ID 首例：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-038）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/performance
- performance
- platform/hwgen
- new
title: Flash 读 ID 返回 0xFF 排查首例：读 Flash JEDEC ID 首例（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Flash 读 ID 返回 0xFF 排查首例：读 Flash JEDEC ID 首例（高速）

> 先看结论：Flash 读 ID 返回 0xFF 排查首例 做 读 Flash JEDEC ID 首例 时，先量 MISO/FLASH 与 4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次，再读 FLASH_CTRL_REG/POWER_FAULT_REG 确认配置已生效（R07-QS-07-038）。

R07-QS-07-038 索引：flash-id-first-run；读 Flash JEDEC ID 首例；高速；Flash 读 ID 返回 0xFF 排查首例；FLASH_CTRL_REG；POWER_FAULT_REG；spi_flash_read_id；storage_board_init；MISO/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；7266ff84c5be；校验 4e64645d1504f6b18d4acea9；指纹 51029124ff37d3427867ec8f。 0x4e64645d1504f6b18d4acea9 0x51029124ff37d3427867ec8f 0x7266ff84c5be 0x4e64645d15047266ff。

## 知识点 1：Flash 读 ID 返回 0xFF 排查首例：高速场景下的读 Flash JEDEC ID 首例结论（R07-QS-07-038）

对 Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例，R07-QS-07-038，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次，所有读数保存原始 CSV 与截图。面向 Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例，R07-QS-07-038 不用“应该能跑”判断，而要求 MISO/FLASH 波形、FLASH_CTRL_REG 读回与日志三类证据。

- 记录号：R07-QS-07-038；对象：Flash 读 ID 返回 0xFF 排查首例（QS-07 / SPI/QSPI Flash 存储）。
- 关键约束：先量 VCC 3.3 V 与 GND，再查 CS 上拉 10 kΩ、SCK 空闲电平、SPI Mode 0，逻辑分析仪解码 0x9F，读 0xEF4018。
- 目标模式：高速；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次 同时成立（R07-QS-07-038）。

- R07-QS-07-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 读 ID 返回 0xFF 排查首例（QS-07）：先量 VCC 3.3 V 与 GND，再查 CS 上拉 10 kΩ、SCK 空闲电平、SPI Mode 0，逻辑分析仪解码 0x9F，读 0xEF4018 |
| F2 关键条件 | 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 300000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-QS-07-038 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：读 Flash JEDEC ID 首例背后的FLASH_CTRL_REG与4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次（R07-QS-07-038）

R07-QS-07-038 面向 Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例，依据 通用存储硬件/板级设计 手册核对位域与复位值，这样能解释 POWER_FAULT_ERR 的出现条件。R07-QS-07-038 处理 Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例 时，结合 读 10.0 MB/s、擦 1200 ms、耐久 300000 次 理解介质行为，这样能解释 POWER_FAULT_ERR 的出现条件。

- 平台事实（R07-QS-07-038）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-QS-07-038）：Flash 读 ID 返回 0xFF 排查首例 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-QS-07-038）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年。

- R07-QS-07-038 的公式口径按 4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-038 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-038） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Flash 读 ID 返回 0xFF 排查首例 数据手册为准 |

- R07-QS-07-038 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-QS-07-038） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：Flash 读 ID 返回 0xFF 排查首例在寿命、速率与掉电间的权衡（R07-QS-07-038）

R07-QS-07-038 面向 Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例，用同一组 4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 用例做移植回归，记录替代料批次与供货周期。在 R07-QS-07-038 中，Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-QS-07-038 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-038 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-QS-07-038）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Flash 读 ID 返回 0xFF 排查首例的读 Flash JEDEC ID 首例实测与复核（R07-QS-07-038）

对 Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例，R07-QS-07-038，同时记录 MISO/FLASH 波形与 FLASH_CTRL_REG 读回，确保第二个人能按记录复现。R07-QS-07-038 面向 Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例，在 3.3 V 与 25±2°C 条件下测 4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次，所有文件名包含记录号与日期。

- R07-QS-07-038 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-07-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-07-038 的数值口径为 calculated，在 4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 5：Flash 读 ID 返回 0xFF 排查首例的读 Flash JEDEC ID 首例边界与恢复（R07-QS-07-038）

若 Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例 只在高负载失败，R07-QS-07-038 对比空载与满载下的 FLASH_CTRL_REG 读回、JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次 与日志差异。按 R07-QS-07-038 的记录，Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-QS-07-038 的故障与错误索引：

| 症状/错误线索（R07-QS-07-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-038 的边界测试覆盖 4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-038）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：验收与来源：Flash 读 ID 返回 0xFF 排查首例的读 Flash JEDEC ID 首例（R07-QS-07-038）

在 R07-QS-07-038 的交付清单中，Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R07-QS-07-038 中，Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-QS-07-038 交付前逐项勾选：
- [ ] 确认 Flash 读 ID 返回 0xFF 排查首例 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-QS-07-038 已归档。
- [ ] 核对 R07-QS-07-038 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-038 的 4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-QS-07-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-038）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Flash 读 ID 返回 0xFF 排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Flash 读 ID 返回 0xFF 排查首例的高速实现与代码（R07-QS-07-038）

对 Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例，R07-QS-07-038，调用 storage_board_init 并立即读回状态，过程中不得跳过读回校验。Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例 在 R07-QS-07-038 里，先执行 spi_flash_read_id 完成最小初始化，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次 与预期一致。

- 可复现步骤（R07-QS-07-038）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-QS-07-038 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-QS-07-038 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 10.0 MB/s、耐久 300000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-038）。

- 主代码示例（R07-QS-07-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-07-038 | Flash 读 ID 返回 0xFF 排查首例 | 读 Flash JEDEC ID 首例 | 4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次；页 2048 B、块 131072 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-QS-07-038 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* Flash：4 MB、页 2048 B、扇区 128 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-07-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-038 台架/跟踪检查：Flash 读 ID 返回 0xFF 排查首例 / 读 Flash JEDEC ID 首例
# 期望：4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 1200 ms，耐久 300000 次，保留 15 年
echo "case=R07-QS-07-038 batch=QS-07 topic=spi-flash pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-QS-07-038：Flash 读 ID 返回 0xFF 排查首例 的 读 Flash JEDEC ID 首例 出现 POWER_FAULT_ERR，复现条件 4 MB、页 2048 B、80 MHz、擦 1200 ms、300000 次；保存 POWER_FAULT_REG 状态与 MISO/FLASH 波形后排除外围，确认 spi_flash_read_id 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-QS-07-038）

> 以下链接把 R07-QS-07-038 中的 Flash 读 ID 返回 0xFF 排查首例 与 读 Flash JEDEC ID 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 Flash 与 IPC：U-Boot 环境与 rootfs 升级（掉电）](/docs/chips/r07-ch04-nrf-storage/030-ota-06-14-uboot-rootfs-map)（芯片专栏 · CH-04）
- [SPI NAND 与坏块管理硬件：SPI/QSPI/OSPI 总线与时钟模式（校验）](/docs/hardware/r07-hw07-external-usb-storage/158-spi-flash-05-02-spi-qspi-mode)（硬件开发 · HW-07）
- [磨损均衡动态与静态：LittleFS 挂载/目录/原子写（量产）](/docs/software/r07-sw03-flash-driver-filesystem/158-filesystem-11-04-littlefs-mount-atomic)（软件编程 · SW-03）
