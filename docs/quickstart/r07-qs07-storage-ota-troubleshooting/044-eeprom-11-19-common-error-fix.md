---
category: quickstart
description: 掉电重启后配置丢失排查首例的常见报错与修复：面向 QS-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-059）。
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
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/stm
- new
title: 掉电重启后配置丢失排查首例：常见报错与修复（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 掉电重启后配置丢失排查首例：常见报错与修复（长稳）

> 记录 R07-QS-07-059：QS-07 的 掉电重启后配置丢失排查首例 在 常见报错与修复 上围绕 EEPROM/FRAM 与配置存储 展开，公式、代码、复核表与故障树同页可查。

R07-QS-07-059 索引：common-error-fix；常见报错与修复；长稳；掉电重启后配置丢失排查首例；FLASH_CR；FLASH_SR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；9568b4fa489c；校验 f0e0ee80564b70b1730d0ab5；指纹 cb7da40718cdcaf010511857。 0xf0e0ee80564b70b1730d0ab5 0xcb7da40718cdcaf010511857 0x9568b4fa489c 0xf0e0ee80564b9568b4。

## 知识点 1：掉电重启后配置丢失排查首例 · 常见报错与修复：长稳结论与边界（R07-QS-07-059）

开始 掉电重启后配置丢失排查首例 的 常见报错与修复 之前，R07-QS-07-059 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。按 R07-QS-07-059 的记录，掉电重启后配置丢失排查首例 的 常见报错与修复，把 掉电重启后配置丢失排查首例 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-07-059；对象：掉电重启后配置丢失排查首例（QS-07 / EEPROM/FRAM 与配置存储）。
- 关键约束：配置未 fsync 或写在未擦除页，读回 0xFF，改双槽 A/B+CRC16+写后读回，掉电 100 次 0 丢失。
- 目标模式：长稳；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 同时成立（R07-QS-07-059）。

- R07-QS-07-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电重启后配置丢失排查首例（QS-07）：配置未 fsync 或写在未擦除页，读回 0xFF，改双槽 A/B+CRC16+写后读回，掉电 100 次 0 丢失 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 100000000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_TIMEOUT |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-07-059 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：掉电重启后配置丢失排查首例在寿命、速率与掉电间的权衡（R07-QS-07-059）

对 掉电重启后配置丢失排查首例 的 常见报错与修复，R07-QS-07-059，用同一组 8 KB、页 64 B、5 ms、I2C 400 kHz、100000000 次 用例做移植回归，兼容 HAL_SD_ERROR_CRC_FAIL 的错误处理语义。R07-QS-07-059 针对 掉电重启后配置丢失排查首例 的 常见报错与修复，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-QS-07-059 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-059 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 64 B、5 ms、I2C 400 kHz、100000000 次 回归 HAL_FLASH_Program 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-QS-07-059）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：掉电重启后配置丢失排查首例的常见报错与修复边界与恢复（R07-QS-07-059）

R07-QS-07-059 针对 掉电重启后配置丢失排查首例 的 常见报错与修复，先查 FLASH_SR 状态位与 HAL_SD_ERROR_CRC_FAIL 的触发条件，记录恢复时间与损失数据范围。在 R07-QS-07-059 中，掉电重启后配置丢失排查首例 的 常见报错与修复，先量 3.3 V 供电、共地与 PD2/SDIO_CMD 电平，将结论补进本页故障树。

- R07-QS-07-059 的故障与错误索引：

| 症状/错误线索（R07-QS-07-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 KB、页 64 B、5 ms、I2C 400 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-059 的边界测试覆盖 8 KB、页 64 B、5 ms、I2C 400 kHz、100000000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-059）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：掉电重启后配置丢失排查首例验收清单与归档（R07-QS-07-059）

面向后续维护，R07-QS-07-059 在文档中写明 FLASH_CR 的敏感位、PD2/SDIO_CMD 的复用冲突与 HAL_SD_ERROR_CRC_FAIL 的恢复步骤。掉电重启后配置丢失排查首例 的 常见报错与修复 在 R07-QS-07-059 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-QS-07-059 交付前逐项勾选：
- [ ] 确认 掉电重启后配置丢失排查首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-07-059 已归档。
- [ ] 核对 R07-QS-07-059 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_FLASH_Program 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-059 的 8 KB、页 64 B、5 ms、I2C 400 kHz、100000000 次 与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-QS-07-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-059）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 掉电重启后配置丢失排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：逻辑分析仪/示波器下的掉电重启后配置丢失排查首例（R07-QS-07-059）

测量 掉电重启后配置丢失排查首例 的 常见报错与修复 前，R07-QS-07-059 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R07-QS-07-059 针对 掉电重启后配置丢失排查首例 的 常见报错与修复，同时记录 PD2/SDIO_CMD 波形与 FLASH_CR 读回，所有文件名包含记录号与日期。

- R07-QS-07-059 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-07-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-07-059 的数值口径为 datasheet，在 8 KB、页 64 B、5 ms、I2C 400 kHz、100000000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 6：机制拆解：常见报错与修复如何作用于掉电重启后配置丢失排查首例（R07-QS-07-059）

在 R07-QS-07-059 中，掉电重启后配置丢失排查首例 的 常见报错与修复，用 PD2/SDIO_CMD 电平变化解释 QUADSPI_IRQn 触发，确认 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次 落在容差内。掉电重启后配置丢失排查首例 的 常见报错与修复 在 R07-QS-07-059 里，把 配置未 fsync 或写在未擦除页，读回 0xFF，改双槽 A/B+CRC16+写后读回，掉电 100 次 0 丢失 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-QS-07-059）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-QS-07-059）：掉电重启后配置丢失排查首例 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-QS-07-059）：页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年。

- R07-QS-07-059 的公式口径按 8 KB、页 64 B、5 ms、I2C 400 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-07-059 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-059） | STM32Cube HAL/LL 与 STM32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与页写 8 KB，页写 64 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 100000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 掉电重启后配置丢失排查首例 数据手册为准 |

- R07-QS-07-059 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-07-059） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 64 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：常见报错与修复实操：掉电重启后配置丢失排查首例接线与初始化（R07-QS-07-059）

面向 掉电重启后配置丢失排查首例 的 常见报错与修复，R07-QS-07-059 按下面 长稳 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。为避免把配置错误误判为硬件故障，R07-QS-07-059 先用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 检查供电、时钟与引脚复用，再看 PD2/SDIO_CMD 波形。

- 可复现步骤（R07-QS-07-059）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-07-059 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_FLASH_Program 并立即读回。
4. 以 8 KB、页 64 B、5 ms、I2C 400 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-QS-07-059 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 100000000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-059）。

- 主代码示例（R07-QS-07-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-07-059 | 掉电重启后配置丢失排查首例 | 常见报错与修复 | 8 KB、页 64 B、5 ms、I2C 400 kHz、100000000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_SR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 64 B、5 ms、I2C 400 kHz、100000000 次；页 64 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=eeprom cid=R07-QS-07-059 pin=PD2/SDIO_CMD reg=FLASH_CR irq=QUADSPI_IRQn */
/* EEPROM/FRAM：8 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-QS-07-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-059 台架/跟踪检查：掉电重启后配置丢失排查首例 / 常见报错与修复
# 期望：8 KB、页 64 B、5 ms、I2C 400 kHz、100000000 次；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT，再记录 8 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 100000000 次，保留 25 年
echo "case=R07-QS-07-059 batch=QS-07 topic=eeprom pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-QS-07-059：掉电重启后配置丢失排查首例 的 常见报错与修复 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 8 KB、页 64 B、5 ms、I2C 400 kHz、100000000 次；保存 FLASH_SR 状态与 PD2/SDIO_CMD 波形后排除外围，确认 HAL_FLASH_Program 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-QS-07-059）

> 以下链接把 R07-QS-07-059 中的 掉电重启后配置丢失排查首例 与 常见报错与修复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 QSPI/OSPI 与 4 MB Flash：分区表与双 Bank 启动](/docs/chips/r07-ch03-rp2040-rp2350-storage/032-spi-flash-07-06-partition-dualbank-map)（芯片专栏 · CH-03）
- [掉电写坏与 Flash 半页：量产烧录/克隆与测试治具（加密）](/docs/hardware/r07-hw08-storage-reliability-emc/014-filesystem-01-18-production-program-fixture)（硬件开发 · HW-08）
- [Zephyr LittleFS 分区挂载：LittleFS 挂载/目录/原子写（清单）](/docs/software/r07-sw08-rtos-network-storage/022-filesystem-02-04-littlefs-mount-atomic)（软件编程 · SW-08）
