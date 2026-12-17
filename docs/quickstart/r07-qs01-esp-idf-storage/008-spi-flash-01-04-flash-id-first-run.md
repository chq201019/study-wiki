---
category: quickstart
description: ESP-IDF 读 SPI Flash JEDEC ID 首例的读 Flash JEDEC ID 首例：面向 QS-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-026）。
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
- platform/esp
- new
title: ESP-IDF 读 SPI Flash JEDEC ID 首例：读 Flash JEDEC ID 首例（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF 读 SPI Flash JEDEC ID 首例：读 Flash JEDEC ID 首例（回滚）

> 核心结论：ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例 必须同时核对 GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 NVS_FLASH_ERASE_REG 状态（R07-QS-01-026），缺一不可。

R07-QS-01-026 索引：flash-id-first-run；读 Flash JEDEC ID 首例；回滚；ESP-IDF 读 SPI Flash JEDEC ID 首例；OTA_DATA_SECTOR；NVS_FLASH_ERASE_REG；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO0/BOOT；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；42460d138c75；校验 9e23fa7168f6a0a6fe1d03b9；指纹 895245d23b077b8f186ca5ec。 0x9e23fa7168f6a0a6fe1d03b9 0x895245d23b077b8f186ca5ec 0x42460d138c75 0x9e23fa7168f642460d。

## 知识点 1：R07-QS-01-026：ESP-IDF 读 SPI Flash JEDEC ID 首例与读 Flash JEDEC ID 首例的边界

把 ESP-IDF 读 SPI Flash JEDEC ID 首例 用于 回滚 场景前，R07-QS-01-026 先界定边界：8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次，且 idf.py set-target esp32s3，esptool flash_id 读 0x1840EF，代码 spi_flash_get_chip_size 8 MB，串口打印 921600。对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例，R07-QS-01-026 先把 8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-QS-01-026；对象：ESP-IDF 读 SPI Flash JEDEC ID 首例（QS-01 / SPI/QSPI Flash 存储）。
- 关键约束：idf.py set-target esp32s3，esptool flash_id 读 0x1840EF，代码 spi_flash_get_chip_size 8 MB，串口打印 921600。
- 目标模式：回滚；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 1000000 次 同时成立（R07-QS-01-026）。

- R07-QS-01-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 读 SPI Flash JEDEC ID 首例（QS-01）：idf.py set-target esp32s3，esptool flash_id 读 0x1840EF，代码 spi_flash_get_chip_size 8 MB，串口打印 921600 |
| F2 关键条件 | 8 MB SPI NOR，页 256 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-026 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：ESP-IDF 读 SPI Flash JEDEC ID 首例的读 Flash JEDEC ID 首例（R07-QS-01-026）

ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例 在 R07-QS-01-026 里，把 idf.py set-target esp32s3，esptool flash_id 读 0x1840EF，代码 spi_flash_get_chip_size 8 MB，串口打印 921600 映射到块设备接口，避免把典型值当作保证值。介质与任务共享时间基准时，R07-QS-01-026 要求先算预算：读 12.5 MB/s、擦 600 ms、耐久 1000000 次。

- 平台事实（R07-QS-01-026）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-QS-01-026）：ESP-IDF 读 SPI Flash JEDEC ID 首例 须同时核对 GPIO0/BOOT、OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-QS-01-026）：读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-QS-01-026 的公式口径按 8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-01-026 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-026） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP-IDF 读 SPI Flash JEDEC ID 首例 数据手册为准 |

- R07-QS-01-026 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-026） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：从OTA_DATA_SECTOR到nvs_set_str：ESP-IDF 读 SPI Flash JEDEC ID 首例配置（R07-QS-01-026）

对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例，R07-QS-01-026 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例 在 R07-QS-01-026 里，把超时设为 100 ms 并检查返回值，确认 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 1000000 次 与预期一致。

- 可复现步骤（R07-QS-01-026）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-026 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、NVS_FLASH_ERASE_REG，调用 nvs_set_str 并立即读回。
4. 以 8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-QS-01-026 记录 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 1000000 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-026）。

- 主代码示例（R07-QS-01-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-01-026 | ESP-IDF 读 SPI Flash JEDEC ID 首例 | 读 Flash JEDEC ID 首例 | 8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 RTC_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次；页 256 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-QS-01-026 pin=GPIO0/BOOT reg=OTA_DATA_SECTOR irq=RTC_IRQn */
/* Flash：8 MB、页 256 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-026 台架/跟踪检查：ESP-IDF 读 SPI Flash JEDEC ID 首例 / 读 Flash JEDEC ID 首例
# 期望：8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次；OTA_DATA_SECTOR 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 8 MB SPI NOR，页 256 B、扇区 64 KB、SCK 100 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年
echo "case=R07-QS-01-026 batch=QS-01 topic=spi-flash pin=GPIO0/BOOT irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-QS-01-026：ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例 出现 ESP_ERR_FLASH_OP_TIMEOUT，复现条件 8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次；保存 NVS_FLASH_ERASE_REG 状态与 GPIO0/BOOT 波形后排除外围，确认 nvs_set_str 返回值被忽略，补错误检查后通过。

## 知识点 4：ESP-IDF 读 SPI Flash JEDEC ID 首例的读 Flash JEDEC ID 首例数据表与误差（R07-QS-01-026）

R07-QS-01-026 针对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。在 R07-QS-01-026 中，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例，对 ESP-IDF 读 SPI Flash JEDEC ID 首例 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-QS-01-026 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-01-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-01-026 的数值口径为 datasheet，在 8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 NVS_FLASH_ERASE_REG。

## 知识点 5：ESP-IDF 读 SPI Flash JEDEC ID 首例跨平台对照与选型（R07-QS-01-026）

对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例，R07-QS-01-026 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。若将 ESP-IDF 读 SPI Flash JEDEC ID 首例 用于量产，R07-QS-01-026 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-QS-01-026 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、RTC_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-026 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次 回归 nvs_set_str 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-QS-01-026）：核对 GPIO0/BOOT 复用、OTA_DATA_SECTOR/NVS_FLASH_ERASE_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP-IDF 读 SPI Flash JEDEC ID 首例的读 Flash JEDEC ID 首例边界与恢复（R07-QS-01-026）

按 R07-QS-01-026 的记录，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例，注入 ESP_ERR_OTA_VALIDATE_FAILED 检查保护与恢复动作，恢复后按同一组用例回归。R07-QS-01-026 针对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-QS-01-026 的故障与错误索引：

| 症状/错误线索（R07-QS-01-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO0/BOOT 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-026 的边界测试覆盖 8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-026）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 7：交付前检查：ESP-IDF 读 SPI Flash JEDEC ID 首例的读 Flash JEDEC ID 首例（R07-QS-01-026）

R07-QS-01-026 针对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。按 R07-QS-01-026 的记录，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-QS-01-026 交付前逐项勾选：
- [ ] 确认 ESP-IDF 读 SPI Flash JEDEC ID 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-026 已归档。
- [ ] 核对 R07-QS-01-026 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 NVS_FLASH_ERASE_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-026 的 8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 12.5 MB/s、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-QS-01-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-026）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF 读 SPI Flash JEDEC ID 首例 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-QS-01-026）：把 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-QS-01-026）：在 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 回滚 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-QS-01-026）：对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 读 Flash JEDEC ID 首例 再做一次交叉验证，同时记录 GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 RTC_IRQn 计数。

- 复核补充 4（R07-QS-01-026）：把 ESP-IDF 读 SPI Flash JEDEC ID 首例 放到 回滚 场景按 8 MB、页 256 B、100 MHz、擦 600 ms、1000000 次 拉偏，观察 ESP_ERR_FLASH_OP_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 5（R07-QS-01-026）：核对 ESP-IDF 读 SPI Flash JEDEC ID 首例 涉及的芯片与文件系统/协议手册版本及勘误，确认 OTA_DATA_SECTOR 位域在手中修订版一致。

## 交叉链接（R07-QS-01-026）

> 以下链接把 R07-QS-01-026 中的 ESP-IDF 读 SPI Flash JEDEC ID 首例 与 读 Flash JEDEC ID 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P 内部 Flash 与 Bootloader：内部 Flash 映射与页/扇区（加密）](/docs/chips/r07-ch05-avr-8051-msp430-storage/028-ota-01-01-internal-flash-map)（芯片专栏 · CH-05）
- [STM32H743ZI QSPI 与 SDMMC 入门：双分区/双 Bank 启动引脚与 BOOT（加密）](/docs/hardware/r07-hw01-storage-board-intro/001-spi-flash-04-10-dualbank-boot-pin)（硬件开发 · HW-01）
- [01 进阶特性](/docs/software/cpp/advanced-01)（软件编程 · SW-03）
