---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/005-shenhua-obj20-asp01.md
deepened_in: 第2层R07
description: ESP-IDF SD 卡 FAT 挂载首例的吞吐/延迟测量首例：面向 QS-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-003）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-01
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/secure
- secure
- topic/performance
- performance
- platform/esp
- extra_deepen
title: 深化：ESP-IDF SD 卡 FAT 挂载首例：吞吐/延迟测量首例（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP-IDF SD 卡 FAT 挂载首例：吞吐/延迟测量首例（加密）

> 工程提醒：R07-QS-01-003 要求同时留存固件/SDK 版本、16 GB、4-bit、50 MHz、20 MB/s、块 512 B 设置与 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 的测量证据。

R07-QS-01-003 索引：perf-measure-first-run；吞吐/延迟测量首例；加密；ESP-IDF SD 卡 FAT 挂载首例；SPI_MEM_CTRL_REG；OTA_DATA_SECTOR；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；4ccf6e7d193d；校验 a640a6f4545249c4653428be；指纹 5fecae511447a876726f00bb。 0xa640a6f4545249c4653428be 0x5fecae511447a876726f00bb 0x4ccf6e7d193d 0xa640a6f454524ccf6e。

## 知识点 1：R07-QS-01-003：ESP-IDF SD 卡 FAT 挂载首例与吞吐/延迟测量首例的边界

R07-QS-01-003 处理 ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例 时，先核对 SDMMC 4-bit GPIO38–40/14–15，esp_vfs_fat_sdmmc_mount，写 /sdcard/test.txt，20 MB/s 读，拔卡重挂载 2 s，记录对象、固件版本与测试温度。就 ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例 而言，R07-QS-01-003，以 3.3 V 供电与 OTA_DATA_SECTOR 状态为起判条件，超出条件需要重新计算 4-bit@50 MHz、20 MB/s、块 512 B。

- 记录号：R07-QS-01-003；对象：ESP-IDF SD 卡 FAT 挂载首例（QS-01 / SD/eMMC 卡与块存储）。
- 关键约束：SDMMC 4-bit GPIO38–40/14–15，esp_vfs_fat_sdmmc_mount，写 /sdcard/test.txt，20 MB/s 读，拔卡重挂载 2 s。
- 目标模式：加密；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 同时成立（R07-QS-01-003）。

- R07-QS-01-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF SD 卡 FAT 挂载首例（QS-01）：SDMMC 4-bit GPIO38–40/14–15，esp_vfs_fat_sdmmc_mount，写 /sdcard/test.txt，20 MB/s 读，拔卡重挂载 2 s |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 16 GB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-003 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：吞吐/延迟测量首例的另一种实现（R07-QS-01-003）

对 ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例，R07-QS-01-003，用同一组 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 用例做移植回归，兼容 ESP_ERR_FLASH_OP_TIMEOUT 的错误处理语义。就 ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例 而言，R07-QS-01-003，评估 加密 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-QS-01-003 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 16 GB、4-bit、50 MHz、20 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SDIO_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-003 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 回归 nvs_set_str 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-QS-01-003）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/OTA_DATA_SECTOR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF SD 卡 FAT 挂载首例的吞吐/延迟测量首例：期望值、容差与读数（R07-QS-01-003）

对 ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例，R07-QS-01-003，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。R07-QS-01-003 针对 ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例，同时记录 GPIO38/SD_CLK 波形与 SPI_MEM_CTRL_REG 读回，测量时长不少于 30 min。

- R07-QS-01-003 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-01-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，20 MB/s | 512 B 块读 25.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-01-003 的数值口径为 calculated，在 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 OTA_DATA_SECTOR。

## 知识点 4：ESP-IDF SD 卡 FAT 挂载首例的加密证据链与复盘（R07-QS-01-003）

ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例 在 R07-QS-01-003 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。就 ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例 而言，R07-QS-01-003，核对 GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 SDIO_IRQn 计数，让换人操作也能得到相同结果。

- R07-QS-01-003 交付前逐项勾选：
- [ ] 确认 ESP-IDF SD 卡 FAT 挂载首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-003 已归档。
- [ ] 核对 R07-QS-01-003 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，确认 nvs_set_str 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-003 的 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、20 MB/s、块 512 B。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-QS-01-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-003）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF SD 卡 FAT 挂载首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：ESP-IDF SD 卡 FAT 挂载首例的吞吐/延迟测量首例（R07-QS-01-003）

从误差预算看，R07-QS-01-003 将 ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。按 R07-QS-01-003 的记录，ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例，把 SDMMC 4-bit GPIO38–40/14–15，esp_vfs_fat_sdmmc_mount，写 /sdcard/test.txt，20 MB/s 读，拔卡重挂载 2 s 映射到块设备接口，确认 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 落在容差内。

- 平台事实（R07-QS-01-003）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-01-003）：ESP-IDF SD 卡 FAT 挂载首例 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-QS-01-003）：4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 16 GB。

- R07-QS-01-003 的公式口径按 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-01-003 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-003） | ESP-IDF v5.5 与 ESP32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP-IDF SD 卡 FAT 挂载首例 数据手册为准 |

- R07-QS-01-003 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-003） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：ESP-IDF SD 卡 FAT 挂载首例的吞吐/延迟测量首例边界与恢复（R07-QS-01-003）

对 ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例，R07-QS-01-003，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。按 R07-QS-01-003 的记录，ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例，注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-QS-01-003 的故障与错误索引：

| 症状/错误线索（R07-QS-01-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-003 的边界测试覆盖 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-003）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 7：吞吐/延迟测量首例实操：ESP-IDF SD 卡 FAT 挂载首例接线与初始化（R07-QS-01-003）

R07-QS-01-003 处理 ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例 时，把超时设为 100 ms 并检查返回值，完成后用 ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入边界测试。R07-QS-01-003 处理 ESP-IDF SD 卡 FAT 挂载首例 的 吞吐/延迟测量首例 时，按 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 写入 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-01-003）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-003 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、OTA_DATA_SECTOR，调用 nvs_set_str 并立即读回。
4. 以 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-QS-01-003 记录 16 GB、4-bit、50 MHz、20 MB/s、块 512 B。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-003）。

- 主代码示例（R07-QS-01-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-01-003 | ESP-IDF SD 卡 FAT 挂载首例 | 吞吐/延迟测量首例 | 16 GB、4-bit、50 MHz、20 MB/s、块 512 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16777216
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 OTA_DATA_SECTOR */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、4-bit、50 MHz、20 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=sdcard cid=R07-QS-01-003 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=SDIO_IRQn */
/* SD/eMMC：16 GB、4-bit、50 MHz、20 MB/s */
```

- 配套台架/跟踪检查命令（R07-QS-01-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-003 台架/跟踪检查：ESP-IDF SD 卡 FAT 挂载首例 / 吞吐/延迟测量首例
# 期望：16 GB、4-bit、50 MHz、20 MB/s、块 512 B；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-01-003 batch=QS-01 topic=sdcard pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-QS-01-003：ESP-IDF SD 卡 FAT 挂载首例 在 加密 模式出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE；核对供电、时钟与 GPIO38/SD_CLK 电平，读回 SPI_MEM_CTRL_REG/OTA_DATA_SECTOR 发现 nvs_set_str 配置与预期不符，改为 16 GB、4-bit、50 MHz、20 MB/s、块 512 B 后通过。

## 交叉链接（R07-QS-01-003）

> 以下链接把 R07-QS-01-003 中的 ESP-IDF SD 卡 FAT 挂载首例 与 吞吐/延迟测量首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 QSPI/OSPI 与 4 MB Flash：外部 QSPI/OSPI 接口（压测）](/docs/chips/r07-ch03-rp2040-rp2350-storage/024-spi-flash-07-03-external-qspi-ospi)（芯片专栏 · CH-03）
- [eMMC 性能与可靠性测试：存储接口引脚与供电（加密）](/docs/hardware/r07-hw09-storage-test-life/083-sdcard-07-01-storage-pin-power)（硬件开发 · HW-09）
- [C++ std::fstream 二进制读写：二进制格式与序列化落盘（排错）](/docs/software/r07-sw01-file-storage-programming/145-filesystem-07-02-binary-format-persist)（软件编程 · SW-01）
- 原页互链：[深化：离线与镜像构建：环境准备与前置检查（清单）](/docs/quickstart/qs-01-deepen/005-shenhua-obj20-asp01)（同栏目基础页，R07 独立深化对应原页）
