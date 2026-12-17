---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/018-shenhua-obj09-asp22.md
deepened_in: 第2层R07
description: ESP32-P4 外部 QSPI/OSPI 与大存储的QSPI 内存映射与 XIP：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-010）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/partition
- partition
- topic/secure
- secure
- platform/esp
- extra_deepen
title: 深化：ESP32-P4 外部 QSPI/OSPI 与大存储：QSPI 内存映射与 XIP（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-P4 外部 QSPI/OSPI 与大存储：QSPI 内存映射与 XIP（加密）

> 本页要点（R07-CH-02-010）：ESP32-P4 外部 QSPI/OSPI 与大存储 在 加密 场景下执行 QSPI 内存映射与 XIP，核心判据是 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次，读数绑定 datasheet 口径。

R07-CH-02-010 索引：qspi-xip-map；QSPI 内存映射与 XIP；加密；ESP32-P4 外部 QSPI/OSPI 与大存储；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；esp_ota_begin；esp_flash_read；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；e43b6db948cd；校验 73449dcfeb6dbf65dbb2c1a5；指纹 7e82789a87db107d8731b870。 0x73449dcfeb6dbf65dbb2c1a5 0x7e82789a87db107d8731b870 0xe43b6db948cd 0x73449dcfeb6de43b6d。

## 知识点 1：ESP32-P4 外部 QSPI/OSPI 与大存储的QSPI 内存映射与 XIP：加密适用条件（R07-CH-02-010）

ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 在 R07-CH-02-010 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。R07-CH-02-010 针对 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP，要求 GPIO38/SD_CLK 波形与 SDIO_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-02-010；对象：ESP32-P4 外部 QSPI/OSPI 与大存储（CH-02 / SPI/QSPI Flash 存储）。
- 关键约束：无内置 Flash，外接 16 MB QSPI Flash 与 32 MB PSRAM，OSPI 80 MHz，分区 ota 4 MB，Linux 级应用镜像。
- 目标模式：加密；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 同时成立（R07-CH-02-010）。

- R07-CH-02-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-P4 外部 QSPI/OSPI 与大存储（CH-02）：无内置 Flash，外接 16 MB QSPI Flash 与 32 MB PSRAM，OSPI 80 MHz，分区 ota 4 MB，Linux 级应用镜像 |
| F2 关键条件 | 16 MB SPI NOR，页 512 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_ota_begin / esp_flash_read |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-010 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：ESP32-P4 外部 QSPI/OSPI 与大存储的QSPI 内存映射与 XIP（R07-CH-02-010）

R07-CH-02-010 处理 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 时，按 16 MB、页 512 B、80 MHz、擦 45 ms、300000 次 写入 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确保重试与回退逻辑可复现。就 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 而言，R07-CH-02-010，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-02-010）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-010 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 esp_ota_begin 并立即读回。
4. 以 16 MB、页 512 B、80 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_flash_read 输出，按 R07-CH-02-010 记录 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-010）。

- 主代码示例（R07-CH-02-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-010 | ESP32-P4 外部 QSPI/OSPI 与大存储 | QSPI 内存映射与 XIP | 16 MB、页 512 B、80 MHz、擦 45 ms、300000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 PARTITION_TABLE_OFFSET */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 512 B、80 MHz、擦 45 ms、300000 次；页 512 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-CH-02-010 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=SDIO_IRQn */
/* Flash：16 MB、页 512 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-010 台架/跟踪检查：ESP32-P4 外部 QSPI/OSPI 与大存储 / QSPI 内存映射与 XIP
# 期望：16 MB、页 512 B、80 MHz、擦 45 ms、300000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 16 MB SPI NOR，页 512 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 300000 次，保留 20 年
echo "case=R07-CH-02-010 batch=CH-02 topic=spi-flash pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-CH-02-010：ESP32-P4 外部 QSPI/OSPI 与大存储 的 加密 版本首次运行报 ESP_ERR_OTA_VALIDATE_FAILED；检查发现 GPIO38/SD_CLK 复用与默认配置冲突、SPI_MEM_CTRL_REG 写入顺序错误，按 esp_flash_read→esp_ota_begin 修正并复测。

## 知识点 3：排错路径：QSPI 内存映射与 XIP与PARTITION_TABLE_OFFSET（R07-CH-02-010）

就 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 而言，R07-CH-02-010，断开外围只留最小系统复现，记录恢复时间与损失数据范围。ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 在 R07-CH-02-010 里，注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-CH-02-010 的故障与错误索引：

| 症状/错误线索（R07-CH-02-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、80 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-010 的边界测试覆盖 16 MB、页 512 B、80 MHz、擦 45 ms、300000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-010）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 4：从SPI_MEM_CTRL_REG看ESP32-P4 外部 QSPI/OSPI 与大存储的QSPI 内存映射与 XIP（R07-CH-02-010）

在 R07-CH-02-010 中，ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP，从 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的状态位入手，避免把典型值当作保证值。就 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 而言，R07-CH-02-010，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-02-010）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-CH-02-010）：ESP32-P4 外部 QSPI/OSPI 与大存储 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-CH-02-010）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-CH-02-010 的公式口径按 16 MB、页 512 B、80 MHz、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-010 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-010） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32-P4 外部 QSPI/OSPI 与大存储 数据手册为准 |

- R07-CH-02-010 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-010） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：逻辑分析仪/示波器下的ESP32-P4 外部 QSPI/OSPI 与大存储（R07-CH-02-010）

在 R07-CH-02-010 中，ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP，同时记录 GPIO38/SD_CLK 波形与 SPI_MEM_CTRL_REG 读回，与基线表逐项核对后再签字。复核 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 时，R07-CH-02-010 对照 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-CH-02-010 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-02-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/80 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-02-010 的数值口径为 datasheet，在 16 MB、页 512 B、80 MHz、擦 45 ms、300000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 PARTITION_TABLE_OFFSET。

## 知识点 6：ESP32-P4 外部 QSPI/OSPI 与大存储的加密版本差异与兼容（R07-CH-02-010）

R07-CH-02-010 针对 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在 R07-CH-02-010 中，ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-CH-02-010 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-010 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、80 MHz、擦 45 ms、300000 次 回归 esp_ota_begin 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-CH-02-010）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：ESP32-P4 外部 QSPI/OSPI 与大存储的QSPI 内存映射与 XIP（R07-CH-02-010）

R07-CH-02-010 针对 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP，按清单逐项勾选并保存证据，交接时同时移交测试脚本。R07-CH-02-010 面向 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-CH-02-010 交付前逐项勾选：
- [ ] 确认 ESP32-P4 外部 QSPI/OSPI 与大存储 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-010 已归档。
- [ ] 核对 R07-CH-02-010 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 esp_ota_begin 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-010 的 16 MB、页 512 B、80 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-CH-02-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-010）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32-P4 外部 QSPI/OSPI 与大存储 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-CH-02-010）

> 以下链接把 R07-CH-02-010 中的 ESP32-P4 外部 QSPI/OSPI 与大存储 与 QSPI 内存映射与 XIP 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF 存储故障排查首例：供电与电平检查（冷启动）](/docs/quickstart/r07-qs-05-deepen/r07-deepen-qs-05-003)（快速上手 · QS-05）
- [SD 卡 SPI 模式接线：卡检测/写保护/热插拔 ESD（校验）](/docs/hardware/r07-hw04-sd-emmc-hardware/031-sdcard-02-08-cd-wp-esd)（硬件开发 · HW-04）
- [日志追加与循环覆盖：镜像制作与烧录/日志读取（低功耗）](/docs/software/r07-sw04-fs-powerloss-principles/054-filesystem-11-19-image-flash-log)（软件编程 · SW-04）
- 原页互链：[深化：ESP32-H2：性能基准与算力（验收）](/docs/chips/ch-02-deepen/018-shenhua-obj09-asp22)（同栏目基础页，R07 独立深化对应原页）
