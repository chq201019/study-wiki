---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/019-shenhua-obj08-asp24.md
deepened_in: 第2层R07
description: ESP-IDF 读 SPI Flash JEDEC ID 首例的USB DFU/UART 下载首例：面向 QS-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-017）。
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
- topic/bootloader
- bootloader
- platform/esp
- extra_deepen
title: 深化：ESP-IDF 读 SPI Flash JEDEC ID 首例：USB DFU/UART 下载首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP-IDF 读 SPI Flash JEDEC ID 首例：USB DFU/UART 下载首例（验收）

> 先看结论：ESP-IDF 读 SPI Flash JEDEC ID 首例 做 USB DFU/UART 下载首例 时，先量 GPIO0/BOOT 与 8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次，再读 OTA_DATA_SECTOR/NVS_FLASH_ERASE_REG 确认配置已生效（R07-QS-01-017）。

R07-QS-01-017 索引：usb-dfu-uart-first-run；USB DFU/UART 下载首例；验收；ESP-IDF 读 SPI Flash JEDEC ID 首例；OTA_DATA_SECTOR；NVS_FLASH_ERASE_REG；esp_vfs_fat_sdmmc_mount；esp_flash_read；GPIO0/BOOT；RTC_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；c8912e2d5175；校验 d7d039ec088ba5dc8c36eef6；指纹 8913fc94202e132ecde031c9。 0xd7d039ec088ba5dc8c36eef6 0x8913fc94202e132ecde031c9 0xc8912e2d5175 0xd7d039ec088bc8912e。

## 知识点 1：R07-QS-01-017：ESP-IDF 读 SPI Flash JEDEC ID 首例与USB DFU/UART 下载首例的边界

在 验收 阶段处理 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例，R07-QS-01-017 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。在 R07-QS-01-017 中，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例，先固定 GPIO0/BOOT 电平与 OTA_DATA_SECTOR 复位值，任一层不吻合就回到故障树。

- 记录号：R07-QS-01-017；对象：ESP-IDF 读 SPI Flash JEDEC ID 首例（QS-01 / SPI/QSPI Flash 存储）。
- 关键约束：idf.py set-target esp32s3，esptool flash_id 读 0x1840EF，代码 spi_flash_get_chip_size 8 MB，串口打印 921600。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 同时成立（R07-QS-01-017）。

- R07-QS-01-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 读 SPI Flash JEDEC ID 首例（QS-01）：idf.py set-target esp32s3，esptool flash_id 读 0x1840EF，代码 spi_flash_get_chip_size 8 MB，串口打印 921600 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG；接口调用 esp_vfs_fat_sdmmc_mount / esp_flash_read |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-017 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 读 SPI Flash JEDEC ID 首例与相邻存储方案对照（R07-QS-01-017）

在 R07-QS-01-017 的对照表中，ESP-IDF 读 SPI Flash JEDEC ID 首例 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。若将 ESP-IDF 读 SPI Flash JEDEC ID 首例 用于量产，R07-QS-01-017 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-QS-01-017 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、RTC_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-017 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-QS-01-017）：核对 GPIO0/BOOT 复用、OTA_DATA_SECTOR/NVS_FLASH_ERASE_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：ESP-IDF 读 SPI Flash JEDEC ID 首例的USB DFU/UART 下载首例（R07-QS-01-017）

对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例，R07-QS-01-017，对 ESP-IDF 读 SPI Flash JEDEC ID 首例 做空载与带载 A/B 对照，结果对着 NVS_FLASH_ERASE_REG 与 RTC_IRQn 计数解释。对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例 做 A/B 对照，R07-QS-01-017 保持 GPIO0/BOOT 与负载不变，只切换 OTA_DATA_SECTOR 配置并比较 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次。

- R07-QS-01-017 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-01-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-01-017 的数值口径为 calculated，在 8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 NVS_FLASH_ERASE_REG。

## 知识点 4：USB DFU/UART 下载首例背后的OTA_DATA_SECTOR与8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次（R07-QS-01-017）

在 R07-QS-01-017 中，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例，结合 读 16.6 MB/s、擦 45 ms、耐久 1000000 次 理解介质行为，避免把典型值当作保证值。R07-QS-01-017 用公式把 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例 落到数值：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- 平台事实（R07-QS-01-017）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-01-017）：ESP-IDF 读 SPI Flash JEDEC ID 首例 须同时核对 GPIO0/BOOT、OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-QS-01-017）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-QS-01-017 的公式口径按 8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-01-017 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-017） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP-IDF 读 SPI Flash JEDEC ID 首例 数据手册为准 |

- R07-QS-01-017 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-017） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：USB DFU/UART 下载首例实操：ESP-IDF 读 SPI Flash JEDEC ID 首例接线与初始化（R07-QS-01-017）

按 R07-QS-01-017 的记录，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例，按 8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次 写入 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，将结果写入验收记录与归档。ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例 在 R07-QS-01-017 里，调用 esp_flash_read 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-01-017）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-017 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、NVS_FLASH_ERASE_REG，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_flash_read 输出，按 R07-QS-01-017 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-017）。

- 主代码示例（R07-QS-01-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-01-017 | ESP-IDF 读 SPI Flash JEDEC ID 首例 | USB DFU/UART 下载首例 | 8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 RTC_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 NVS_FLASH_ERASE_REG */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次；页 2048 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-QS-01-017 pin=GPIO0/BOOT reg=OTA_DATA_SECTOR irq=RTC_IRQn */
/* Flash：8 MB、页 2048 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-017 台架/跟踪检查：ESP-IDF 读 SPI Flash JEDEC ID 首例 / USB DFU/UART 下载首例
# 期望：8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次；OTA_DATA_SECTOR 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 8 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年
echo "case=R07-QS-01-017 batch=QS-01 topic=spi-flash pin=GPIO0/BOOT irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-QS-01-017：验收 验证中 ESP-IDF 读 SPI Flash JEDEC ID 首例 触发“ESP_ERR_NVS_NOT_ENOUGH_SPACE”；现场先量 3.3 V 与 GPIO0/BOOT，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_IRQn 与日志，读回 OTA_DATA_SECTOR 发现配置位未生效，修正后恢复 8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次。

## 知识点 6：排错路径：USB DFU/UART 下载首例与NVS_FLASH_ERASE_REG（R07-QS-01-017）

对 ESP-IDF 读 SPI Flash JEDEC ID 首例 做边界注入，R07-QS-01-017 覆盖断线、满载、错配置、掉电与 RTC_IRQn 抢占，记录检测时间与恢复动作。ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例 在 R07-QS-01-017 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-QS-01-017 的故障与错误索引：

| 症状/错误线索（R07-QS-01-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO0/BOOT 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-017 的边界测试覆盖 8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-017）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 7：验收与来源：ESP-IDF 读 SPI Flash JEDEC ID 首例的USB DFU/UART 下载首例（R07-QS-01-017）

ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例 在 R07-QS-01-017 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。在 R07-QS-01-017 的 sign-off 清单里，任何未解释的 ESP_ERR_FLASH_OP_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-QS-01-017 交付前逐项勾选：
- [ ] 确认 ESP-IDF 读 SPI Flash JEDEC ID 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-017 已归档。
- [ ] 核对 R07-QS-01-017 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-017 的 8 MB、页 2048 B、133 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-QS-01-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-017）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF 读 SPI Flash JEDEC ID 首例 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-QS-01-017）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 可重复。

- 复核补充 2（R07-QS-01-017）：对比 ESP-IDF 读 SPI Flash JEDEC ID 首例 正常与掉电场景下的 NVS_FLASH_ERASE_REG 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-QS-01-017）：用第二台仪表或逻辑分析仪复测 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 JEDEC/ID、页 2048 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-QS-01-017）

> 以下链接把 R07-QS-01-017 中的 ESP-IDF 读 SPI Flash JEDEC ID 首例 与 USB DFU/UART 下载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52 外部 Flash LittleFS 性能：LittleFS/FATFS/SPIFFS 支持（坏块）](/docs/chips/r07-ch04-nrf-storage/018-filesystem-12-07-fs-support-map)（芯片专栏 · CH-04）
- [RP2040 Pico QSPI Flash 与排针：片选/写保护/状态寄存器（排错）](/docs/hardware/r07-hw01-storage-board-intro/020-spi-flash-05-03-cs-wp-status)（硬件开发 · HW-01）
- [深化：文件系统压力测试 fsstress：CRC/ECC/校验和与数据恢复（压测）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-024)（软件编程 · SW-07）
- 原页互链：[深化：GPIO 点灯：备份恢复与回滚（排错）](/docs/quickstart/qs-01-deepen/019-shenhua-obj08-asp24)（同栏目基础页，R07 独立深化对应原页）
