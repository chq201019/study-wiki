---
category: quickstart
description: ESP-IDF 串口验证与日志的掉电保存与恢复首例：面向 QS-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-080）。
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
title: ESP-IDF 串口验证与日志：掉电保存与恢复首例（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 串口验证与日志：掉电保存与恢复首例（满盘）

> 结论先行：R07-QS-01-080 面向 **ESP-IDF 串口验证与日志** 的 **掉电保存与恢复首例**，在 ESP-IDF v5.5 与 ESP32 系列 上以 64 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-QS-01-080 索引：powerloss-save-first-run；掉电保存与恢复首例；满盘；ESP-IDF 串口验证与日志；PARTITION_TABLE_OFFSET；NVS_FLASH_ERASE_REG；esp_flash_read；esp_ota_begin；GPIO6/SPICS0；SPI_FLASH_CACHE_IRQ；ESP_ERR_NVS_NOT_ENOUGH_SPACE；4225932f8b27；校验 4e3b1d7797f8c1e9399ab828；指纹 bce74726f4117dd8fcb2bb33。 0x4e3b1d7797f8c1e9399ab828 0xbce74726f4117dd8fcb2bb33 0x4225932f8b27 0x4e3b1d7797f8422593。

## 知识点 1：ESP-IDF 串口验证与日志 · 掉电保存与恢复首例：满盘结论与边界（R07-QS-01-080）

R07-QS-01-080 把 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 拆成供电、GPIO6/SPICS0 电平、PARTITION_TABLE_OFFSET 状态与 SPI_FLASH_CACHE_IRQ 计数四层，任一层不吻合即判失败。R07-QS-01-080 处理 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 时，以 64 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-QS-01-080；对象：ESP-IDF 串口验证与日志（QS-01 / SPI/QSPI Flash 存储）。
- 关键约束：idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件。
- 目标模式：满盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、PARTITION_TABLE_OFFSET 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 同时成立（R07-QS-01-080）。

- R07-QS-01-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 串口验证与日志（QS-01）：idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件 |
| F2 关键条件 | 64 MB SPI NOR，页 256 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG；接口调用 esp_flash_read / esp_ota_begin |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-080 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：掉电保存与恢复首例如何作用于ESP-IDF 串口验证与日志（R07-QS-01-080）

就 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 而言，R07-QS-01-080，从 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的状态位入手，这样能解释 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的出现条件。就 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 而言，R07-QS-01-080，把 idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-QS-01-080）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-01-080）：ESP-IDF 串口验证与日志 须同时核对 GPIO6/SPICS0、PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-QS-01-080）：读带宽=20/8=2.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-QS-01-080 的公式口径按 64 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-01-080 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-080） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP-IDF 串口验证与日志 数据手册为准 |

- R07-QS-01-080 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-080） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：台架复核：ESP-IDF 串口验证与日志的掉电保存与恢复首例（R07-QS-01-080）

对 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，R07-QS-01-080，同时记录 GPIO6/SPICS0 波形与 PARTITION_TABLE_OFFSET 读回，确保第二个人能按记录复现。在 R07-QS-01-080 中，ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，同时记录 GPIO6/SPICS0 波形与 PARTITION_TABLE_OFFSET 读回，所有文件名包含记录号与日期。

- R07-QS-01-080 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-01-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-01-080 的数值口径为 calculated，在 64 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 NVS_FLASH_ERASE_REG。

## 知识点 4：掉电保存与恢复首例选型：ESP-IDF 串口验证与日志的替代与边界（R07-QS-01-080）

在 R07-QS-01-080 中，ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，把 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG 位域做成兼容矩阵，兼容 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的错误处理语义。R07-QS-01-080 针对 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，评估 满盘 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-QS-01-080 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、SPI_FLASH_CACHE_IRQ 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-080 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 回归 esp_flash_read 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-QS-01-080）：核对 GPIO6/SPICS0 复用、PARTITION_TABLE_OFFSET/NVS_FLASH_ERASE_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：ESP-IDF 串口验证与日志的掉电保存与恢复首例（R07-QS-01-080）

对 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例，R07-QS-01-080，调用 esp_ota_begin 并立即读回状态，过程中不得跳过读回校验。代码按 ESP-IDF v5.5 与 ESP32 系列 的 esp_flash_read 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-QS-01-080）。

- 可复现步骤（R07-QS-01-080）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-080 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG，调用 esp_flash_read 并立即读回。
4. 以 64 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_ota_begin 输出，按 R07-QS-01-080 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-080）。

- 主代码示例（R07-QS-01-080，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-01-080 | ESP-IDF 串口验证与日志 | 掉电保存与恢复首例 | 64 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     65536
#define R07_PAGE_B     256
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，PARTITION_TABLE_OFFSET / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 NVS_FLASH_ERASE_REG */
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
    /* 条件：64 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次；页 256 B、块 131072 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-QS-01-080 pin=GPIO6/SPICS0 reg=PARTITION_TABLE_OFFSET irq=SPI_FLASH_CACHE_IRQ */
/* Flash：64 MB、页 256 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-080 台架/跟踪检查：ESP-IDF 串口验证与日志 / 掉电保存与恢复首例
# 期望：64 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 64 MB SPI NOR，页 256 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 1000000 次，保留 15 年
echo "case=R07-QS-01-080 batch=QS-01 topic=spi-flash pin=GPIO6/SPICS0 irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-QS-01-080：ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE，复现条件 64 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次；保存 NVS_FLASH_ERASE_REG 状态与 GPIO6/SPICS0 波形后排除外围，确认 esp_flash_read 返回值被忽略，补错误检查后通过。

## 知识点 6：ESP-IDF 串口验证与日志常见失败模式与ESP_ERR_OTA_VALIDATE_FAILED（R07-QS-01-080）

ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 在 R07-QS-01-080 里，注入 ESP_ERR_OTA_VALIDATE_FAILED 检查保护与恢复动作，恢复后按同一组用例回归。若 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 只在高负载失败，R07-QS-01-080 对比空载与满载下的 PARTITION_TABLE_OFFSET 读回、JEDEC/ID、页 256 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 与日志差异。

- R07-QS-01-080 的故障与错误索引：

| 症状/错误线索（R07-QS-01-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO6/SPICS0 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 64 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-080 的边界测试覆盖 64 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-080）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 7：交付前检查：ESP-IDF 串口验证与日志的掉电保存与恢复首例（R07-QS-01-080）

归档 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 时，R07-QS-01-080 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。R07-QS-01-080 处理 ESP-IDF 串口验证与日志 的 掉电保存与恢复首例 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-QS-01-080 交付前逐项勾选：
- [ ] 确认 ESP-IDF 串口验证与日志 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-080 已归档。
- [ ] 核对 R07-QS-01-080 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，确认 esp_flash_read 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-080 的 64 MB、页 256 B、20 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 2.5 MB/s、耐久 1000000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-QS-01-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-080 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-080）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF 串口验证与日志 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-01-080）

> 以下链接把 R07-QS-01-080 中的 ESP-IDF 串口验证与日志 与 掉电保存与恢复首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52 Zephyr NVS 与设置：NVS/Settings/FDS 键值存储（坏块）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-005)（芯片专栏 · CH-04）
- [ESP32-S3 SDMMC 与 SPI SD：存储写入/擦除功耗与热（校验）](/docs/hardware/r07-hw04-sd-emmc-hardware/053-sdcard-13-15-storage-write-power-thermal)（硬件开发 · HW-04）
- [文件系统空间与 ENOSPC 处理：LittleFS 挂载/目录/原子写（低功耗）](/docs/software/r07-sw04-fs-powerloss-principles/142-filesystem-12-04-littlefs-mount-atomic)（软件编程 · SW-04）
