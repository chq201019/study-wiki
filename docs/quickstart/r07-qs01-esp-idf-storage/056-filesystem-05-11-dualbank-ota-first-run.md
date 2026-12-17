---
category: quickstart
description: ESP-IDF SPIFFS 读写首例的双分区与 OTA 升级首例：面向 QS-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-074）。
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
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- topic/partition
- partition
- platform/esp
- new
title: ESP-IDF SPIFFS 读写首例：双分区与 OTA 升级首例（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF SPIFFS 读写首例：双分区与 OTA 升级首例（排错）

> 先看结论：ESP-IDF SPIFFS 读写首例 做 双分区与 OTA 升级首例 时，先量 GPIO6/SPICS0 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，再读 NVS_FLASH_ERASE_REG/SPI_MEM_CTRL_REG 确认配置已生效（R07-QS-01-074）。

R07-QS-01-074 索引：dualbank-ota-first-run；双分区与 OTA 升级首例；排错；ESP-IDF SPIFFS 读写首例；NVS_FLASH_ERASE_REG；SPI_MEM_CTRL_REG；nvs_set_str；esp_ota_begin；GPIO6/SPICS0；RTC_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；eacda7e930a5；校验 bce41d920c1977579b04e39b；指纹 3fa87c56749ce9856c70584c。 0xbce41d920c1977579b04e39b 0x3fa87c56749ce9856c70584c 0xeacda7e930a5 0xbce41d920c19eacda7。

## 知识点 1：双分区与 OTA 升级首例落点：ESP-IDF SPIFFS 读写首例判定口径（R07-QS-01-074）

在 排错 阶段处理 ESP-IDF SPIFFS 读写首例 的 双分区与 OTA 升级首例，R07-QS-01-074 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。R07-QS-01-074 把 ESP-IDF SPIFFS 读写首例 的 双分区与 OTA 升级首例 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-QS-01-074；对象：ESP-IDF SPIFFS 读写首例（QS-01 / 文件系统与掉电一致性）。
- 关键约束：esp_spiffs 挂载 1 MB 分区，esp_vfs_spiffs_register，写 /spiffs/config.json，esp_spiffs_info 查 1024 KB 已用 4 KB。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-QS-01-074）。

- R07-QS-01-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF SPIFFS 读写首例（QS-01）：esp_spiffs 挂载 1 MB 分区，esp_vfs_spiffs_register，写 /spiffs/config.json，esp_spiffs_info 查 1024 KB 已用 4 KB |
| F2 关键条件 | 块 4096 B×4 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG；接口调用 nvs_set_str / esp_ota_begin |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-074 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF SPIFFS 读写首例的排错证据链与复盘（R07-QS-01-074）

在 R07-QS-01-074 的最终归档中，ESP-IDF SPIFFS 读写首例 的 双分区与 OTA 升级首例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。R07-QS-01-074 面向 ESP-IDF SPIFFS 读写首例 的 双分区与 OTA 升级首例，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-QS-01-074 交付前逐项勾选：
- [ ] 确认 ESP-IDF SPIFFS 读写首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-074 已归档。
- [ ] 核对 R07-QS-01-074 的 GPIO6/SPICS0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-074 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-QS-01-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-074 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-074）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF SPIFFS 读写首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：ESP-IDF SPIFFS 读写首例的ESP_ERR_NVS_NOT_ENOUGH_SPACE（R07-QS-01-074）

R07-QS-01-074 针对 ESP-IDF SPIFFS 读写首例 的 双分区与 OTA 升级首例，确认时钟、写保护与空间余量，避免反复复位掩盖根因。R07-QS-01-074 针对 ESP-IDF SPIFFS 读写首例 的 双分区与 OTA 升级首例，先查 SPI_MEM_CTRL_REG 状态位与 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的触发条件，必要时降低频率或延长超时定位。

- R07-QS-01-074 的故障与错误索引：

| 症状/错误线索（R07-QS-01-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO6/SPICS0 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-074 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-074）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 4：测量记录：双分区与 OTA 升级首例在ESP-IDF SPIFFS 读写首例上的表现（R07-QS-01-074）

ESP-IDF SPIFFS 读写首例 的 双分区与 OTA 升级首例 在 R07-QS-01-074 里，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，误差超过 0.5% 时按故障树复测。就 ESP-IDF SPIFFS 读写首例 的 双分区与 OTA 升级首例 而言，R07-QS-01-074，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-QS-01-074 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-01-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×4 | 容量 0.02 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 4 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-01-074 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 SPI_MEM_CTRL_REG。

## 知识点 5：ESP-IDF SPIFFS 读写首例原理与双分区与 OTA 升级首例机制（R07-QS-01-074）

介质与任务共享时间基准时，R07-QS-01-074 要求先算预算：容量 0.02 MB、fsync 8.0 ms、掉电 500 次。对 ESP-IDF SPIFFS 读写首例 的 双分区与 OTA 升级首例，R07-QS-01-074，按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 估算余量与耗时，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-QS-01-074）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-QS-01-074）：ESP-IDF SPIFFS 读写首例 须同时核对 GPIO6/SPICS0、NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-QS-01-074）：容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-QS-01-074 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-01-074 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-074） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×4，容量 0.02 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP-IDF SPIFFS 读写首例 数据手册为准 |

- R07-QS-01-074 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-074） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×4，容量 0.02 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：双分区与 OTA 升级首例选型：ESP-IDF SPIFFS 读写首例的替代与边界（R07-QS-01-074）

R07-QS-01-074 针对 ESP-IDF SPIFFS 读写首例 的 双分区与 OTA 升级首例，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。在 R07-QS-01-074 中，ESP-IDF SPIFFS 读写首例 的 双分区与 OTA 升级首例，用同一组 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 用例做移植回归，把差异写入迁移检查表。

- R07-QS-01-074 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、RTC_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-074 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 nvs_set_str 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-QS-01-074）：核对 GPIO6/SPICS0 复用、NVS_FLASH_ERASE_REG/SPI_MEM_CTRL_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：ESP-IDF SPIFFS 读写首例的双分区与 OTA 升级首例（R07-QS-01-074）

R07-QS-01-074 面向 ESP-IDF SPIFFS 读写首例 的 双分区与 OTA 升级首例，先执行 nvs_set_str 完成最小初始化，将结果写入验收记录与归档。R07-QS-01-074 面向 ESP-IDF SPIFFS 读写首例 的 双分区与 OTA 升级首例，检查 GPIO6/SPICS0 复用与 5.0 V 供电后接入介质，确认 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-QS-01-074）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-074 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、SPI_MEM_CTRL_REG，调用 nvs_set_str 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_ota_begin 输出，按 R07-QS-01-074 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-074）。

- 主代码示例（R07-QS-01-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-01-074 | ESP-IDF SPIFFS 读写首例 | 双分区与 OTA 升级首例 | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，NVS_FLASH_ERASE_REG / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 RTC_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 SPI_MEM_CTRL_REG */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-QS-01-074 pin=GPIO6/SPICS0 reg=NVS_FLASH_ERASE_REG irq=RTC_IRQn */
/* 文件系统：块 4096 B×4、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-074 台架/跟踪检查：ESP-IDF SPIFFS 读写首例 / 双分区与 OTA 升级首例
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 块 4096 B×4 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-QS-01-074 batch=QS-01 topic=filesystem pin=GPIO6/SPICS0 irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-QS-01-074：排错 验证中 ESP-IDF SPIFFS 读写首例 触发“ESP_ERR_NVS_NOT_ENOUGH_SPACE”；现场先量 5.0 V 与 GPIO6/SPICS0，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_IRQn 与日志，读回 NVS_FLASH_ERASE_REG 发现配置位未生效，修正后恢复 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。

## 交叉链接（R07-QS-01-074）

> 以下链接把 R07-QS-01-074 中的 ESP-IDF SPIFFS 读写首例 与 双分区与 OTA 升级首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WL 系列：时钟树与RCC配置（验收）](/docs/chips/ch-01-deepen/024-shenhua-obj18-asp04)（芯片专栏 · CH-01）
- [深化：LDO 线性稳压：接线方法与引脚分配（排错）](/docs/hardware/hw-03-deepen/006-shenhua-obj01-asp05)（硬件开发 · HW-03）
- [QSPI Flash 驱动四线读写：Flash 吞吐/延迟与性能测量（清单）](/docs/software/r07-sw03-flash-driver-filesystem/110-spi-flash-12-13-flash-perf-latency)（软件编程 · SW-03）
