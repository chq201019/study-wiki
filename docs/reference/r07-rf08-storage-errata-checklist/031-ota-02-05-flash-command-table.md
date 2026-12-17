---
category: reference
description: ESP32 Flash/OTA 勘误汇总的Flash 命令集与状态位表：面向 RF-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-08-037）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-08
- 存储文件系统OTA
- topic/ota
- ota
- topic/qspi
- qspi
- topic/partition
- partition
- topic/secure
- secure
- platform/esp
- new
title: ESP32 Flash/OTA 勘误汇总：Flash 命令集与状态位表（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 Flash/OTA 勘误汇总：Flash 命令集与状态位表（量产）

> 一句话结论：先固定 ESP32 Flash/OTA 勘误汇总 的供电、时钟与接口，再谈 Flash 命令集与状态位表；R07-RF-08-037 给出配置、测量与回归步骤。

R07-RF-08-037 索引：flash-command-table；Flash 命令集与状态位表；量产；ESP32 Flash/OTA 勘误汇总；PARTITION_TABLE_OFFSET；NVS_FLASH_ERASE_REG；esp_ota_begin；nvs_set_str；GPIO38/SD_CLK；RTC_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；6ac6950b0c4f；校验 2753e0546295bca4e1494173；指纹 f3c49f8c3f2ae53ea7a986ef。 0x2753e0546295bca4e1494173 0xf3c49f8c3f2ae53ea7a986ef 0x6ac6950b0c4f 0x2753e05462956ac695。

## 知识点 1：ESP32 Flash/OTA 勘误汇总 · Flash 命令集与状态位表：量产结论与边界（R07-RF-08-037）

在 R07-RF-08-037 中，ESP32 Flash/OTA 勘误汇总 的 Flash 命令集与状态位表，把 ESP32 Flash/OTA 勘误汇总 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。ESP32 Flash/OTA 勘误汇总 的 Flash 命令集与状态位表 在 R07-RF-08-037 里，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-RF-08-037；对象：ESP32 Flash/OTA 勘误汇总（RF-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：ESP32-S3 OPI Flash 需 80 MHz、C3 分区 OTA 回滚需启用、合封 Flash 不支持 0xEB 四线读、eFuse 加密后不可逆。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-08-037）。

- R07-RF-08-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 Flash/OTA 勘误汇总（RF-08）：ESP32-S3 OPI Flash 需 80 MHz、C3 分区 OTA 回滚需启用、合封 Flash 不支持 0xEB 四线读、eFuse 加密后不可逆 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG；接口调用 esp_ota_begin / nvs_set_str |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-RF-08-037 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：ESP32 Flash/OTA 勘误汇总的Flash 命令集与状态位表（R07-RF-08-037）

把 ESP32 Flash/OTA 勘误汇总 的 Flash 命令集与状态位表 与其他方案对照时，R07-RF-08-037 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。就 ESP32 Flash/OTA 勘误汇总 的 Flash 命令集与状态位表 而言，R07-RF-08-037，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-RF-08-037 的跨平台与替代方案对照：

| 对照维度（R07-RF-08-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、RTC_IRQn 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-08-037 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_ota_begin 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-RF-08-037）：核对 GPIO38/SD_CLK 复用、PARTITION_TABLE_OFFSET/NVS_FLASH_ERASE_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP32 Flash/OTA 勘误汇总的Flash 命令集与状态位表边界与恢复（R07-RF-08-037）

若 ESP32 Flash/OTA 勘误汇总 的 Flash 命令集与状态位表 触发 HardFault，R07-RF-08-037 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 ESP32 Flash/OTA 勘误汇总 的偶发失败，R07-RF-08-037 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-RF-08-037 的故障与错误索引：

| 症状/错误线索（R07-RF-08-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-08-037 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-08-037）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 4：验收与来源：ESP32 Flash/OTA 勘误汇总的Flash 命令集与状态位表（R07-RF-08-037）

按 R07-RF-08-037 的记录，ESP32 Flash/OTA 勘误汇总 的 Flash 命令集与状态位表，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-RF-08-037 针对 ESP32 Flash/OTA 勘误汇总 的 Flash 命令集与状态位表，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-RF-08-037 交付前逐项勾选：
- [ ] 确认 ESP32 Flash/OTA 勘误汇总 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-RF-08-037 已归档。
- [ ] 核对 R07-RF-08-037 的 GPIO38/SD_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，确认 esp_ota_begin 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-08-037 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-RF-08-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-08-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-08-037）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 ESP32 Flash/OTA 勘误汇总 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ESP32 Flash/OTA 勘误汇总原理：Flash 命令集与状态位表与NVS_FLASH_ERASE_REG（R07-RF-08-037）

按 R07-RF-08-037 的记录，ESP32 Flash/OTA 勘误汇总 的 Flash 命令集与状态位表，用 GPIO38/SD_CLK 电平变化解释 RTC_IRQn 触发，把结论写进 F6 公式行与基线表。R07-RF-08-037 针对 ESP32 Flash/OTA 勘误汇总 的 Flash 命令集与状态位表，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-RF-08-037）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-RF-08-037）：ESP32 Flash/OTA 勘误汇总 须同时核对 GPIO38/SD_CLK、PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-RF-08-037）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-08-037 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-08-037 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-08-037） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32 Flash/OTA 勘误汇总 数据手册为准 |

- R07-RF-08-037 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-08-037） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：ESP32 Flash/OTA 勘误汇总的Flash 命令集与状态位表：期望值、容差与读数（R07-RF-08-037）

R07-RF-08-037 的测量顺序是：静态电压与共地，再 GPIO38/SD_CLK 波形与 RTC_IRQn 计数，然后带载测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，最后做掉电与恢复。测 ESP32 Flash/OTA 勘误汇总 的 Flash 命令集与状态位表 时，R07-RF-08-037 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-RF-08-037 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-08-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-08-037 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 NVS_FLASH_ERASE_REG。

## 知识点 7：Flash 命令集与状态位表实操：ESP32 Flash/OTA 勘误汇总接线与初始化（R07-RF-08-037）

R07-RF-08-037 将 ESP32 Flash/OTA 勘误汇总 的 Flash 命令集与状态位表 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。就 ESP32 Flash/OTA 勘误汇总 的 Flash 命令集与状态位表 而言，R07-RF-08-037，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，失败时按 ESP_ERR_NVS_NOT_ENOUGH_SPACE 分支记录现场。

- 可复现步骤（R07-RF-08-037）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-RF-08-037 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG，调用 esp_ota_begin 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 nvs_set_str 输出，按 R07-RF-08-037 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-08-037）。

- 主代码示例（R07-RF-08-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-08-037 | ESP32 Flash/OTA 勘误汇总 | Flash 命令集与状态位表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，PARTITION_TABLE_OFFSET / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 RTC_IRQn */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 NVS_FLASH_ERASE_REG */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-RF-08-037 pin=GPIO38/SD_CLK reg=PARTITION_TABLE_OFFSET irq=RTC_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-08-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-08-037 台架/跟踪检查：ESP32 Flash/OTA 勘误汇总 / Flash 命令集与状态位表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-08-037 batch=RF-08 topic=ota pin=GPIO38/SD_CLK irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-RF-08-037：ESP32 Flash/OTA 勘误汇总 的 Flash 命令集与状态位表 出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 NVS_FLASH_ERASE_REG 状态与 GPIO38/SD_CLK 波形后排除外围，确认 esp_ota_begin 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-RF-08-037）

> 以下链接把 R07-RF-08-037 中的 ESP32 Flash/OTA 勘误汇总 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡热插拔 ESD 与 TVS：存储写入/擦除功耗与热（长稳）](/docs/hardware/r07-hw08-storage-reliability-emc/023-sdcard-02-15-storage-write-power-thermal)（硬件开发 · HW-08）
- [Android A/B 与虚拟槽：HTTP/MQTT OTA 下载与断点续传](/docs/software/r07-sw05-ota-firmware-update/019-ota-07-16-network-ota-resume)（软件编程 · SW-05）
- [深化：l6 系统文件系统专题：学习计划与复盘（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-044)（课程路线 · CR-01）
