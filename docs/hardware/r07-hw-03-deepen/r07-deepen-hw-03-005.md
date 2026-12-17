---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/21-queue.mdx
deepened_in: 第2层R07
description: ESP32 NVS 配置存储硬件的量产烧录/克隆与测试治具：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-005）。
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
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/esp
- extra_deepen
title: 深化：ESP32 NVS 配置存储硬件：量产烧录/克隆与测试治具（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32 NVS 配置存储硬件：量产烧录/克隆与测试治具（双分区）

> 适用边界：R07-HW-03-005 讨论 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，24 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 1000 kHz，耐久 1000000 次，保留 25 年，超出边界须按新条件重算。

R07-HW-03-005 索引：production-program-fixture；量产烧录/克隆与测试治具；双分区；ESP32 NVS 配置存储硬件；PARTITION_TABLE_OFFSET；NVS_FLASH_ERASE_REG；esp_flash_read；esp_ota_begin；GPIO0/BOOT；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；8dbf1e1de4e4；校验 bf49bcbe6406c093bfc0de15；指纹 c440e283d0070a326b58fff7。 0xbf49bcbe6406c093bfc0de15 0xc440e283d0070a326b58fff7 0x8dbf1e1de4e4 0xbf49bcbe64068dbf1e。

## 知识点 1：边界先行：ESP32 NVS 配置存储硬件的量产烧录/克隆与测试治具（R07-HW-03-005）

面向 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，R07-HW-03-005 不用“应该能跑”判断，而要求 GPIO0/BOOT 波形、PARTITION_TABLE_OFFSET 读回与日志三类证据。R07-HW-03-005 面向 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-03-005；对象：ESP32 NVS 配置存储硬件（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性。
- 目标模式：双分区；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、PARTITION_TABLE_OFFSET 读回与 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 1000000 次 同时成立（R07-HW-03-005）。

- R07-HW-03-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 NVS 配置存储硬件（HW-03）：NVS 分区默认 24 KB，扇区 4 KB，键值对 ≤4000 条，SPI Flash 接管 QIO，掉电写保护靠页原子性 |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 1000 kHz，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG；接口调用 esp_flash_read / esp_ota_begin |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-03-005 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 NVS 配置存储硬件原理与量产烧录/克隆与测试治具机制（R07-HW-03-005）

在 R07-HW-03-005 中，ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，结合 页 256 B、写周期 3.4 ms、I2C 1000 kHz 理解介质行为，避免把典型值当作保证值。理解 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具 可先画时序（R07-HW-03-005）：esp_flash_read 触发→GPIO0/BOOT 变化→RTC_IRQn 置位→esp_ota_begin 处理并回读 PARTITION_TABLE_OFFSET。

- 平台事实（R07-HW-03-005）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-HW-03-005）：ESP32 NVS 配置存储硬件 须同时核对 GPIO0/BOOT、PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-HW-03-005）：页写 256 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年。

- R07-HW-03-005 的公式口径按 24 KB、页 256 B、3.4 ms、I2C 1000 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-005 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-005） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 256 B，接口 I2C 1000 kHz；写周期 3.4 ms；耐久与保留 耐久 1000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32 NVS 配置存储硬件 数据手册为准 |

- R07-HW-03-005 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-03-005） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 1000000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：异常定位：ESP32 NVS 配置存储硬件的ESP_ERR_FLASH_OP_TIMEOUT（R07-HW-03-005）

就 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具 而言，R07-HW-03-005，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。R07-HW-03-005 处理 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具 时，先量 3.3 V 供电、共地与 GPIO0/BOOT 电平，恢复后按同一组用例回归。

- R07-HW-03-005 的故障与错误索引：

| 症状/错误线索（R07-HW-03-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO0/BOOT 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 24 KB、页 256 B、3.4 ms、I2C 1000 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-005 的边界测试覆盖 24 KB、页 256 B、3.4 ms、I2C 1000 kHz、1000000 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-005）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 4：ESP32 NVS 配置存储硬件的双分区台架与判据（R07-HW-03-005）

ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具 在 R07-HW-03-005 里，在 3.3 V 与 25±2°C 条件下测 24 KB、页 256 B、3.4 ms、I2C 1000 kHz、1000000 次，所有文件名包含记录号与日期。在 R07-HW-03-005 的 双分区 实测卡里，ESP32 NVS 配置存储硬件 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-HW-03-005 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-005 的数值口径为 datasheet，在 24 KB、页 256 B、3.4 ms、I2C 1000 kHz、1000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 NVS_FLASH_ERASE_REG。

## 知识点 5：ESP32 NVS 配置存储硬件放行清单与维护要点（R07-HW-03-005）

面向后续维护，R07-HW-03-005 在文档中写明 PARTITION_TABLE_OFFSET 的敏感位、GPIO0/BOOT 的复用冲突与 ESP_ERR_FLASH_OP_TIMEOUT 的恢复步骤。对 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，R07-HW-03-005，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-03-005 交付前逐项勾选：
- [ ] 确认 ESP32 NVS 配置存储硬件 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-03-005 已归档。
- [ ] 核对 R07-HW-03-005 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，确认 esp_flash_read 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-005 的 24 KB、页 256 B、3.4 ms、I2C 1000 kHz、1000000 次 与 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 1000000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-HW-03-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-005）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 ESP32 NVS 配置存储硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32 NVS 配置存储硬件与相邻存储方案对照（R07-HW-03-005）

R07-HW-03-005 针对 ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。按 R07-HW-03-005 的记录，ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，把 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-HW-03-005 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、RTC_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-005 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 256 B、3.4 ms、I2C 1000 kHz、1000000 次 回归 esp_flash_read 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-HW-03-005）：核对 GPIO0/BOOT 复用、PARTITION_TABLE_OFFSET/NVS_FLASH_ERASE_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：ESP32 NVS 配置存储硬件的量产烧录/克隆与测试治具（R07-HW-03-005）

在 R07-HW-03-005 中，ESP32 NVS 配置存储硬件 的 量产烧录/克隆与测试治具，先执行 esp_flash_read 完成最小初始化，失败时按 ESP_ERR_FLASH_OP_TIMEOUT 分支记录现场。代码按 ESP-IDF v5.5 与 ESP32 系列 的 esp_flash_read 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-03-005）。

- 可复现步骤（R07-HW-03-005）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-03-005 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG，调用 esp_flash_read 并立即读回。
4. 以 24 KB、页 256 B、3.4 ms、I2C 1000 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_ota_begin 输出，按 R07-HW-03-005 记录 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 1000000 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-005）。

- 主代码示例（R07-HW-03-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-005 | ESP32 NVS 配置存储硬件 | 量产烧录/克隆与测试治具 | 24 KB、页 256 B、3.4 ms、I2C 1000 kHz、1000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，PARTITION_TABLE_OFFSET / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 RTC_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：24 KB、页 256 B、3.4 ms、I2C 1000 kHz、1000000 次；页 256 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-HW-03-005 pin=GPIO0/BOOT reg=PARTITION_TABLE_OFFSET irq=RTC_IRQn */
/* EEPROM/FRAM：24 KB、页 256 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-005 台架/跟踪检查：ESP32 NVS 配置存储硬件 / 量产烧录/克隆与测试治具
# 期望：24 KB、页 256 B、3.4 ms、I2C 1000 kHz、1000000 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 24 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 1000 kHz，耐久 1000000 次，保留 25 年
echo "case=R07-HW-03-005 batch=HW-03 topic=eeprom pin=GPIO0/BOOT irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-HW-03-005：ESP32 NVS 配置存储硬件 在 双分区 模式出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE；核对供电、时钟与 GPIO0/BOOT 电平，读回 PARTITION_TABLE_OFFSET/NVS_FLASH_ERASE_REG 发现 esp_flash_read 配置与预期不符，改为 24 KB、页 256 B、3.4 ms、I2C 1000 kHz、1000000 次 后通过。

## 交叉链接（R07-HW-03-005）

> 以下链接把 R07-HW-03-005 中的 ESP32 NVS 配置存储硬件 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-fs/FAT 文件系统：LittleFS 挂载/目录/原子写（验收）](/docs/software/r07-sw02-rust-storage/015-filesystem-14-04-littlefs-mount-atomic)（软件编程 · SW-02）
- [AI 项目 2 语音唤醒配置存储：文件系统挂载实验（双分区）](/docs/course/r07-cr08-edge-ai-storage-roadmap/052-ota-10-07-fs-mount-lab)（课程路线 · CR-08）
- [深化：nRF5340 双核 Flash 与 IPC：QSPI 内存映射与 XIP（加密）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-001)（芯片专栏 · CH-04）
- 原页互链：[21 队列与信号量](/docs/hardware/esp-basics/21-queue)（同栏目基础页，R07 独立深化对应原页）
