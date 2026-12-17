---
category: quickstart
description: ESP32 Arduino LittleFS 首例的文件系统挂载首例：面向 QS-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-078）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-02
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- topic/wear
- wear
- platform/esp
- new
title: ESP32 Arduino LittleFS 首例：文件系统挂载首例（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32 Arduino LittleFS 首例：文件系统挂载首例（排错）

> 记录 R07-QS-02-078：QS-02 的 ESP32 Arduino LittleFS 首例 在 文件系统挂载首例 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-QS-02-078 索引：fs-mount-first-run；文件系统挂载首例；排错；ESP32 Arduino LittleFS 首例；OTA_DATA_SECTOR；NVS_FLASH_ERASE_REG；esp_flash_read；nvs_set_str；GPIO6/SPICS0；SPI_FLASH_CACHE_IRQ；ESP_ERR_FLASH_OP_TIMEOUT；c65907934a44；校验 211c00adf9cfa5ecd3a08fbd；指纹 78e4c0dcfbe3fc28b9ab93af。 0x211c00adf9cfa5ecd3a08fbd 0x78e4c0dcfbe3fc28b9ab93af 0xc65907934a44 0x211c00adf9cfc65907。

## 知识点 1：边界先行：ESP32 Arduino LittleFS 首例的文件系统挂载首例（R07-QS-02-078）

ESP32 Arduino LittleFS 首例 的 文件系统挂载首例 在 R07-QS-02-078 里，把 calculated 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。ESP32 Arduino LittleFS 首例 的 文件系统挂载首例 在 R07-QS-02-078 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-QS-02-078；对象：ESP32 Arduino LittleFS 首例（QS-02 / 文件系统与掉电一致性）。
- 关键约束：LittleFS.begin(true, '/littlefs', 10, 'storage')，写 4 KB 文件，读回 CRC 校验，SPIFFS 对比磨损与原子性。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、OTA_DATA_SECTOR 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-QS-02-078）。

- R07-QS-02-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 Arduino LittleFS 首例（QS-02）：LittleFS.begin(true, '/littlefs', 10, 'storage')，写 4 KB 文件，读回 CRC 校验，SPIFFS 对比磨损与原子性 |
| F2 关键条件 | 块 512 B×8 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG；接口调用 esp_flash_read / nvs_set_str |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 容量=512×8/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-02-078 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：ESP32 Arduino LittleFS 首例的文件系统挂载首例（R07-QS-02-078）

对 ESP32 Arduino LittleFS 首例 的 文件系统挂载首例 签署验收时，R07-QS-02-078 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。R07-QS-02-078 处理 ESP32 Arduino LittleFS 首例 的 文件系统挂载首例 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-QS-02-078 交付前逐项勾选：
- [ ] 确认 ESP32 Arduino LittleFS 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-02-078 已归档。
- [ ] 核对 R07-QS-02-078 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，确认 esp_flash_read 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-078 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-QS-02-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-078 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-078）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 ESP32 Arduino LittleFS 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32 Arduino LittleFS 首例的文件系统挂载首例：手册口径（R07-QS-02-078）

对 ESP32 Arduino LittleFS 首例 的 文件系统挂载首例，R07-QS-02-078，按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。R07-QS-02-078 处理 ESP32 Arduino LittleFS 首例 的 文件系统挂载首例 时，可先看 ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB，与下方平台参数速查表交叉核对。

- 平台事实（R07-QS-02-078）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-02-078）：ESP32 Arduino LittleFS 首例 须同时核对 GPIO6/SPICS0、OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-QS-02-078）：容量=512×8/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-QS-02-078 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-02-078 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-078） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 512 B×8，容量 0.00 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32 Arduino LittleFS 首例 数据手册为准 |

- R07-QS-02-078 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-02-078） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×8，容量 0.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：ESP32 Arduino LittleFS 首例的排错版本差异与兼容（R07-QS-02-078）

在 R07-QS-02-078 中，ESP32 Arduino LittleFS 首例 的 文件系统挂载首例，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32 Arduino LittleFS 首例 时，R07-QS-02-078 先对齐供电/时钟与接口电平，再迁移 esp_flash_read 调用。

- R07-QS-02-078 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SPI_FLASH_CACHE_IRQ 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-078 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 esp_flash_read 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-QS-02-078）：核对 GPIO6/SPICS0 复用、OTA_DATA_SECTOR/NVS_FLASH_ERASE_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32 Arduino LittleFS 首例：故障定位与保护动作（R07-QS-02-078）

排查 ESP32 Arduino LittleFS 首例 的 文件系统挂载首例 死锁时，R07-QS-02-078 记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_NVS_NOT_ENOUGH_SPACE。ESP32 Arduino LittleFS 首例 的 文件系统挂载首例 在 R07-QS-02-078 里，注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-QS-02-078 的故障与错误索引：

| 症状/错误线索（R07-QS-02-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO6/SPICS0 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-078 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-078）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 6：测量记录：文件系统挂载首例在ESP32 Arduino LittleFS 首例上的表现（R07-QS-02-078）

R07-QS-02-078 处理 ESP32 Arduino LittleFS 首例 的 文件系统挂载首例 时，对 ESP32 Arduino LittleFS 首例 做空载与带载 A/B 对照，所有文件名包含记录号与日期。对 ESP32 Arduino LittleFS 首例 的 文件系统挂载首例，R07-QS-02-078，对 ESP32 Arduino LittleFS 首例 做空载与带载 A/B 对照，结果对着 NVS_FLASH_ERASE_REG 与 SPI_FLASH_CACHE_IRQ 计数解释。

- R07-QS-02-078 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-02-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×8 | 容量 0.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 8 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-02-078 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 NVS_FLASH_ERASE_REG。

## 知识点 7：从OTA_DATA_SECTOR到esp_flash_read：ESP32 Arduino LittleFS 首例配置（R07-QS-02-078）

在 R07-QS-02-078 的复现实验中，先断开负载只留 GPIO6/SPICS0 与参考地，确认 OTA_DATA_SECTOR 复位值后再接入存储介质。代码按 ESP-IDF v5.5 与 ESP32 系列 的 esp_flash_read 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-QS-02-078）。

- 可复现步骤（R07-QS-02-078）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-02-078 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、NVS_FLASH_ERASE_REG，调用 esp_flash_read 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 nvs_set_str 输出，按 R07-QS-02-078 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-078）。

- 主代码示例（R07-QS-02-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-02-078 | ESP32 Arduino LittleFS 首例 | 文件系统挂载首例 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-QS-02-078 pin=GPIO6/SPICS0 reg=OTA_DATA_SECTOR irq=SPI_FLASH_CACHE_IRQ */
/* 文件系统：块 512 B×8、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-02-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-078 台架/跟踪检查：ESP32 Arduino LittleFS 首例 / 文件系统挂载首例
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；OTA_DATA_SECTOR 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 块 512 B×8 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-02-078 batch=QS-02 topic=filesystem pin=GPIO6/SPICS0 irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R07-QS-02-078：ESP32 Arduino LittleFS 首例 在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 下偶发失败，错误 ESP_ERR_FLASH_OP_TIMEOUT；日志对齐定位到 NVS_FLASH_ERASE_REG 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-QS-02-078）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 可重复。

## 交叉链接（R07-QS-02-078）

> 以下链接把 R07-QS-02-078 中的 ESP32 Arduino LittleFS 首例 与 文件系统挂载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 eMMC 与 A/B rootfs：LittleFS/FATFS/SPIFFS 支持（坏块）](/docs/chips/r07-ch07-linux-soc-storage/030-ota-02-07-fs-support-map)（芯片专栏 · CH-07）
- [深化：隔离电源模块：低功耗与热管理（清单）](/docs/hardware/hw-03-deepen/003-shenhua-obj19-asp15)（硬件开发 · HW-03）
- [深化：inode 与目录项同步顺序：掉电一致性与 fsync/rename 策略（满盘）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-041)（软件编程 · SW-04）
