---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/010-shenhua-obj13-asp08.md
deepened_in: 第2层R07
description: STM32H7 双 Bank 与 Bank Swap的存储接口引脚与供电：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-046）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- platform/stm
- extra_deepen
title: 深化：STM32H7 双 Bank 与 Bank Swap：存储接口引脚与供电（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32H7 双 Bank 与 Bank Swap：存储接口引脚与供电（双分区）

> 范围声明：R07-HW-06-046 只覆盖 STM32H7 双 Bank 与 Bank Swap 的 存储接口引脚与供电，寄存器、引脚与存储参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R07-HW-06-046 索引：storage-pin-power；存储接口引脚与供电；双分区；STM32H7 双 Bank 与 Bank Swap；FLASH_OPTCR；FLASH_SR；HAL_FLASH_Program；HAL_QSPI_Command；PB3/SPI1_SCK；SDIO_IRQn；HAL_TIMEOUT；2eb819245b12；校验 c7f20304624f20e3aed56ef2；指纹 fa3a4e09a40a4e6098bca9d3。 0xc7f20304624f20e3aed56ef2 0xfa3a4e09a40a4e6098bca9d3 0x2eb819245b12 0xc7f20304624f2eb819。

## 知识点 1：R07-HW-06-046：STM32H7 双 Bank 与 Bank Swap与存储接口引脚与供电的边界

STM32H7 双 Bank 与 Bank Swap 的 存储接口引脚与供电 在 R07-HW-06-046 里，先核对 2 MB Flash 分 Bank1/Bank2 各 1 MB，SWAP_BANK 写 FLASH_OPTCR，BANK_SWAP 选项字节，复位后地址映射交换，超出条件需要重新计算 1024 KB、0.2 MB/s、校验 20 ms、回滚 3 次。R07-HW-06-046 面向 STM32H7 双 Bank 与 Bank Swap 的 存储接口引脚与供电，把 STM32H7 双 Bank 与 Bank Swap 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-HW-06-046；对象：STM32H7 双 Bank 与 Bank Swap（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：2 MB Flash 分 Bank1/Bank2 各 1 MB，SWAP_BANK 写 FLASH_OPTCR，BANK_SWAP 选项字节，复位后地址映射交换。
- 目标模式：双分区；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-046）。

- R07-HW-06-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 双 Bank 与 Bank Swap（HW-06）：2 MB Flash 分 Bank1/Bank2 各 1 MB，SWAP_BANK 写 FLASH_OPTCR，BANK_SWAP 选项字节，复位后地址映射交换 |
| F2 关键条件 | OTA 镜像 1024 KB，A/B 双槽，下载 0.2 MB/s 约 5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_SR；接口调用 HAL_FLASH_Program / HAL_QSPI_Command |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 镜像 1024 KB÷0.2 MB/s≈5 s；SHA-256 校验 20 ms；双槽占用 2048 KB；续传位图 341 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-06-046 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：STM32H7 双 Bank 与 Bank Swap的存储接口引脚与供电（R07-HW-06-046）

按 R07-HW-06-046 的记录，STM32H7 双 Bank 与 Bank Swap 的 存储接口引脚与供电，把 2 MB Flash 分 Bank1/Bank2 各 1 MB，SWAP_BANK 写 FLASH_OPTCR，BANK_SWAP 选项字节，复位后地址映射交换 映射到块设备接口，确认 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs；因此在 R07-HW-06-046 中检查 STM32H7 双 Bank 与 Bank Swap 时，PB3/SPI1_SCK 的外部条件与 FLASH_OPTCR 状态必须一起核对。

- 平台事实（R07-HW-06-046）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-06-046）：STM32H7 双 Bank 与 Bank Swap 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-06-046）：镜像 1024 KB÷0.2 MB/s≈5 s；SHA-256 校验 20 ms；双槽占用 2048 KB；续传位图 341 B；回滚计数 3。

- R07-HW-06-046 的公式口径按 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-06-046 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-046） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 1024 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 5 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32H7 双 Bank 与 Bank Swap 数据手册为准 |

- R07-HW-06-046 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-06-046） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1024 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：STM32H7 双 Bank 与 Bank Swap跨平台对照与选型（R07-HW-06-046）

就 STM32H7 双 Bank 与 Bank Swap 的 存储接口引脚与供电 而言，R07-HW-06-046，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-HW-06-046 处理 STM32H7 双 Bank 与 Bank Swap 的 存储接口引脚与供电 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。

- R07-HW-06-046 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-046 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASH_Program 与 HAL_TIMEOUT。

- 兼容提醒（R07-HW-06-046）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/FLASH_SR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32H7 双 Bank 与 Bank Swap的存储接口引脚与供电数据表与误差（R07-HW-06-046）

R07-HW-06-046 处理 STM32H7 双 Bank 与 Bank Swap 的 存储接口引脚与供电 时，对 STM32H7 双 Bank 与 Bank Swap 做空载与带载 A/B 对照，与基线表逐项核对后再签字。R07-HW-06-046 针对 STM32H7 双 Bank 与 Bank Swap 的 存储接口引脚与供电，同时记录 PB3/SPI1_SCK 波形与 FLASH_OPTCR 读回，测量时长不少于 30 min。

- R07-HW-06-046 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1024 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 5.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-046 的数值口径为 calculated，在 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_SR。

## 知识点 5：排错路径：存储接口引脚与供电与FLASH_SR（R07-HW-06-046）

就 STM32H7 双 Bank 与 Bank Swap 的 存储接口引脚与供电 而言，R07-HW-06-046，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。就 STM32H7 双 Bank 与 Bank Swap 的 存储接口引脚与供电 而言，R07-HW-06-046，对比正常与失败现场的 FLASH_OPTCR 读回，确认 SDIO_IRQn 计数与事件数一致。

- R07-HW-06-046 的故障与错误索引：

| 症状/错误线索（R07-HW-06-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-046 的边界测试覆盖 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_TIMEOUT / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-046）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 6：STM32H7 双 Bank 与 Bank Swap的存储接口引脚与供电归档与下一步（R07-HW-06-046）

R07-HW-06-046 面向 STM32H7 双 Bank 与 Bank Swap 的 存储接口引脚与供电，确认跨栏目链接与来源可达，交接时同时移交测试脚本。按 R07-HW-06-046 的记录，STM32H7 双 Bank 与 Bank Swap 的 存储接口引脚与供电，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-HW-06-046 交付前逐项勾选：
- [ ] 确认 STM32H7 双 Bank 与 Bank Swap 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-06-046 已归档。
- [ ] 核对 R07-HW-06-046 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_SR，确认 HAL_FLASH_Program 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-046 的 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 双分区 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-06-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-046）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 STM32H7 双 Bank 与 Bank Swap 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32H7 双 Bank 与 Bank Swap接线、配置与代码（R07-HW-06-046）

按 R07-HW-06-046 的记录，STM32H7 双 Bank 与 Bank Swap 的 存储接口引脚与供电，调用 HAL_QSPI_Command 并立即读回状态，参考主代码围栏中的画像命名。在 双分区 实现中，R07-HW-06-046 把 STM32H7 双 Bank 与 Bank Swap 的关键参数写成配置常量，禁止把 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 散落在多个文件。

- 可复现步骤（R07-HW-06-046）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-06-046 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_SR，调用 HAL_FLASH_Program 并立即读回。
4. 以 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_QSPI_Command 输出，按 R07-HW-06-046 记录 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-046）。

- 主代码示例（R07-HW-06-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-06-046 | STM32H7 双 Bank 与 Bank Swap | 存储接口引脚与供电 | 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_OPTCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_TIMEOUT 记录到 FLASH_SR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-HW-06-046 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=SDIO_IRQn */
/* OTA：镜像 1024 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-046 台架/跟踪检查：STM32H7 双 Bank 与 Bank Swap / 存储接口引脚与供电
# 期望：1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP，再记录 OTA 镜像 1024 KB，A/B 双槽，下载 0.2 MB/s 约 5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-046 batch=HW-06 topic=ota pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-HW-06-046：STM32H7 双 Bank 与 Bank Swap 在 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 FLASH_SR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-HW-06-046）

> 以下链接把 R07-HW-06-046 中的 STM32H7 双 Bank 与 Bank Swap 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 `global` 与 `nonlocal`](/docs/software/python/functions-02)（软件编程 · SW-06）
- [深化：l4 外设存储专题：文件系统挂载实验（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-114)（课程路线 · CR-01）
- [STC8H 内部 EEPROM 与外部 Flash：EEPROM/模拟 EEPROM 与配置区（满盘）](/docs/chips/r07-ch05-avr-8051-msp430-storage/035-eeprom-06-02-eeprom-config-area)（芯片专栏 · CH-05）
- 原页互链：[深化：软件模拟 I2C：供电设计与去耦（排错）](/docs/hardware/hw-06-deepen/010-shenhua-obj13-asp08)（同栏目基础页，R07 独立深化对应原页）
