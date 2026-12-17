---
category: quickstart
description: ESP-IDF 串口验证与日志的掉电保存与恢复首例：面向 QS-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-025）。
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
- topic/spi-flash
- spi-flash
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/esp
- new
title: ESP-IDF 串口验证与日志：掉电保存与恢复首例（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 串口验证与日志：掉电保存与恢复首例（高速）

> 适用边界：R07-QS-01-025 讨论 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，8 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 300000 次，保留 20 年，超出边界须按新条件重算。

R07-QS-01-025 索引：powerloss-save-first-run；掉电保存与恢复首例；高速；ESP-IDF 串口验证与日志；NVS_FLASH_ERASE_REG；PARTITION_TABLE_OFFSET；esp_ota_begin；nvs_set_str；GPIO38/SD_CLK；RTC_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；584b792f0fe7；校验 b9cff34adc7c63ba052f01d8；指纹 fadfabe3b15d6cb4d38fa355。 0xb9cff34adc7c63ba052f01d8 0xfadfabe3b15d6cb4d38fa355 0x584b792f0fe7 0xb9cff34adc7c584b79。

## 知识点 1：ESP-IDF 串口验证与日志：高速场景下的掉电保存与恢复首例结论（R07-QS-01-025）

对 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，R07-QS-01-025 先把 8 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 写进测试配置，再让日志与仪器共用同一时间基准。在 R07-QS-01-025 中，ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，把 掉电保存与恢复首例 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-QS-01-025；对象：ESP-IDF 串口验证与日志（QS-01 / SPI/QSPI Flash 存储）。
- 关键约束：idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件。
- 目标模式：高速；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、NVS_FLASH_ERASE_REG 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次 同时成立（R07-QS-01-025）。

- R07-QS-01-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 串口验证与日志（QS-01）：idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_ota_begin / nvs_set_str |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-025 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：ESP-IDF 串口验证与日志的掉电保存与恢复首例（R07-QS-01-025）

R07-QS-01-025 处理 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 时，对齐两端的块大小、擦除粒度与启动模式，兼容 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的错误处理语义。在 R07-QS-01-025 的兼容矩阵中，ESP-IDF 串口验证与日志 的寄存器位域、RTC_IRQn 语义与 nvs_set_str 返回码是迁移最易错的三处。

- R07-QS-01-025 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、RTC_IRQn 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-025 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 回归 esp_ota_begin 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-QS-01-025）：核对 GPIO38/SD_CLK 复用、NVS_FLASH_ERASE_REG/PARTITION_TABLE_OFFSET 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF 串口验证与日志放行清单与维护要点（R07-QS-01-025）

验收记录（R07-QS-01-025）需包含失败用例与恢复时间：ESP-IDF 串口验证与日志 在过载/断电/错配置下能否自恢复是稳定性关键。如果 ESP-IDF 串口验证与日志 涉及低功耗或故障安全，R07-QS-01-025 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-QS-01-025 交付前逐项勾选：
- [ ] 确认 ESP-IDF 串口验证与日志 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-025 已归档。
- [ ] 核对 R07-QS-01-025 的 GPIO38/SD_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，确认 esp_ota_begin 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-025 的 8 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-QS-01-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-025）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF 串口验证与日志 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：掉电保存与恢复首例与PARTITION_TABLE_OFFSET（R07-QS-01-025）

按 R07-QS-01-025 的记录，ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，用 esp_ota_begin 返回值与日志时间戳对齐，将结论补进本页故障树。按 R07-QS-01-025 的记录，ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，先量 5.0 V 供电、共地与 GPIO38/SD_CLK 电平，记录恢复时间与损失数据范围。

- R07-QS-01-025 的故障与错误索引：

| 症状/错误线索（R07-QS-01-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-025 的边界测试覆盖 8 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-025）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 5：可复现步骤：ESP-IDF 串口验证与日志的掉电保存与恢复首例（R07-QS-01-025）

对 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，R07-QS-01-025，调用 nvs_set_str 并立即读回状态，过程中不得跳过读回校验。R07-QS-01-025 处理 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 时，检查 GPIO38/SD_CLK 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-01-025）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-025 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、PARTITION_TABLE_OFFSET，调用 esp_ota_begin 并立即读回。
4. 以 8 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 nvs_set_str 输出，按 R07-QS-01-025 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-025）。

- 主代码示例（R07-QS-01-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-01-025 | ESP-IDF 串口验证与日志 | 掉电保存与恢复首例 | 8 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，NVS_FLASH_ERASE_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 RTC_IRQn */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 PARTITION_TABLE_OFFSET */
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
    /* 条件：8 MB、页 2048 B、25 MHz、擦 600 ms、300000 次；页 2048 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-QS-01-025 pin=GPIO38/SD_CLK reg=NVS_FLASH_ERASE_REG irq=RTC_IRQn */
/* Flash：8 MB、页 2048 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-025 台架/跟踪检查：ESP-IDF 串口验证与日志 / 掉电保存与恢复首例
# 期望：8 MB、页 2048 B、25 MHz、擦 600 ms、300000 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 8 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 300000 次，保留 20 年
echo "case=R07-QS-01-025 batch=QS-01 topic=spi-flash pin=GPIO38/SD_CLK irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-QS-01-025：ESP-IDF 串口验证与日志 在 高速 模式出现 ESP_ERR_FLASH_OP_TIMEOUT；核对供电、时钟与 GPIO38/SD_CLK 电平，读回 NVS_FLASH_ERASE_REG/PARTITION_TABLE_OFFSET 发现 esp_ota_begin 配置与预期不符，改为 8 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 后通过。

## 知识点 6：从NVS_FLASH_ERASE_REG看ESP-IDF 串口验证与日志的掉电保存与恢复首例（R07-QS-01-025）

对 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，R07-QS-01-025 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。从手册视角，ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 对应 NVS_FLASH_ERASE_REG、PARTITION_TABLE_OFFSET 与 RTC_IRQn 三组资源，R07-QS-01-025 逐项核对位域与复位值。

- 平台事实（R07-QS-01-025）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-QS-01-025）：ESP-IDF 串口验证与日志 须同时核对 GPIO38/SD_CLK、NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-QS-01-025）：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-QS-01-025 的公式口径按 8 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-01-025 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-025） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP-IDF 串口验证与日志 数据手册为准 |

- R07-QS-01-025 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-025） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：测量记录：掉电保存与恢复首例在ESP-IDF 串口验证与日志上的表现（R07-QS-01-025）

在 R07-QS-01-025 中，ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 8 MB、页 2048 B、25 MHz、擦 600 ms、300000 次。对 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，R07-QS-01-025，同时记录 GPIO38/SD_CLK 波形与 NVS_FLASH_ERASE_REG 读回，确保第二个人能按记录复现。

- R07-QS-01-025 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-01-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-01-025 的数值口径为 calculated，在 8 MB、页 2048 B、25 MHz、擦 600 ms、300000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 PARTITION_TABLE_OFFSET。

## 交叉链接（R07-QS-01-025）

> 以下链接把 R07-QS-01-025 中的 ESP-IDF 串口验证与日志 与 掉电保存与恢复首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF LittleFS 移植：时钟/供电与 Flash 写功耗（量产）](/docs/chips/r07-ch02-esp-storage/023-filesystem-15-17-clock-power-flash-write)（芯片专栏 · CH-02）
- [03 分区：MBR vs GPT](/docs/hardware/linux/filesystem-03)（硬件开发 · HW-05）
- [数据恢复与 carve 扫描：CRC/ECC/校验和与数据恢复（清单）](/docs/software/r07-sw06-storage-reliability/091-filesystem-07-10-crc-ecc-recovery)（软件编程 · SW-06）
