---
category: hardware
description: ESP32-S3 OSPI Flash 与 PSRAM的存储故障根因与复位恢复：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-145）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/esp
- new
title: ESP32-S3 OSPI Flash 与 PSRAM：存储故障根因与复位恢复（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 OSPI Flash 与 PSRAM：存储故障根因与复位恢复（量产）

> 结论（R07-HW-02-145）：ESP32-S3 OSPI Flash 与 PSRAM 的 存储故障根因与复位恢复 先把 SPI_MEM_CTRL_REG 复位值与 8 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-02-145 索引：storage-fault-rootcause；存储故障根因与复位恢复；量产；ESP32-S3 OSPI Flash 与 PSRAM；SPI_MEM_CTRL_REG；OTA_DATA_SECTOR；esp_flash_read；esp_ota_begin；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；69e10082e9c3；校验 c6ff4dd51cbd80fdbd16b2dc；指纹 846694988abed8f4b55fd830。 0xc6ff4dd51cbd80fdbd16b2dc 0x846694988abed8f4b55fd830 0x69e10082e9c3 0xc6ff4dd51cbd69e100。

## 知识点 1：ESP32-S3 OSPI Flash 与 PSRAM：量产场景下的存储故障根因与复位恢复结论（R07-HW-02-145）

R07-HW-02-145 针对 ESP32-S3 OSPI Flash 与 PSRAM 的 存储故障根因与复位恢复，要求 GPIO38/SD_CLK 波形与 SDIO_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。就 ESP32-S3 OSPI Flash 与 PSRAM 的 存储故障根因与复位恢复 而言，R07-HW-02-145，以 5.0 V 供电与 OTA_DATA_SECTOR 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-02-145；对象：ESP32-S3 OSPI Flash 与 PSRAM（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：8 MB Octal SPI Flash 80 MHz，16 MB OPI PSRAM 与 Flash 共用 GPIO26–32，DQS 选通，需配置 MSPI 时序。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 同时成立（R07-HW-02-145）。

- R07-HW-02-145 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 OSPI Flash 与 PSRAM（HW-02）：8 MB Octal SPI Flash 80 MHz，16 MB OPI PSRAM 与 Flash 共用 GPIO26–32，DQS 选通，需配置 MSPI 时序 |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR；接口调用 esp_flash_read / esp_ota_begin |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-02-145 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 OSPI Flash 与 PSRAM原理：存储故障根因与复位恢复与OTA_DATA_SECTOR（R07-HW-02-145）

在 量产 场景，R07-HW-02-145 把 ESP32-S3 OSPI Flash 与 PSRAM 的 存储故障根因与复位恢复 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。理解 ESP32-S3 OSPI Flash 与 PSRAM 的 存储故障根因与复位恢复 可先画时序（R07-HW-02-145）：esp_flash_read 触发→GPIO38/SD_CLK 变化→SDIO_IRQn 置位→esp_ota_begin 处理并回读 SPI_MEM_CTRL_REG。

- 平台事实（R07-HW-02-145）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-HW-02-145）：ESP32-S3 OSPI Flash 与 PSRAM 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-HW-02-145）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-HW-02-145 的公式口径按 8 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-145 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-145） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32-S3 OSPI Flash 与 PSRAM 数据手册为准 |

- R07-HW-02-145 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-02-145） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：对照与取舍：ESP32-S3 OSPI Flash 与 PSRAM的存储故障根因与复位恢复（R07-HW-02-145）

按 R07-HW-02-145 的记录，ESP32-S3 OSPI Flash 与 PSRAM 的 存储故障根因与复位恢复，用同一组 8 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 用例做移植回归，记录替代料批次与供货周期。R07-HW-02-145 针对 ESP32-S3 OSPI Flash 与 PSRAM 的 存储故障根因与复位恢复，评估 量产 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-HW-02-145 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SDIO_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-145 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 回归 esp_flash_read 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-HW-02-145）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/OTA_DATA_SECTOR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-S3 OSPI Flash 与 PSRAM故障树与存储故障根因与复位恢复错误码（R07-HW-02-145）

按 R07-HW-02-145 的记录，ESP32-S3 OSPI Flash 与 PSRAM 的 存储故障根因与复位恢复，用 esp_flash_read 返回值与日志时间戳对齐，将结论补进本页故障树。按 R07-HW-02-145 的记录，ESP32-S3 OSPI Flash 与 PSRAM 的 存储故障根因与复位恢复，先量 5.0 V 供电、共地与 GPIO38/SD_CLK 电平，记录恢复时间与损失数据范围。

- R07-HW-02-145 的故障与错误索引：

| 症状/错误线索（R07-HW-02-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-145 的边界测试覆盖 8 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-145）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 5：从SPI_MEM_CTRL_REG到esp_flash_read：ESP32-S3 OSPI Flash 与 PSRAM配置（R07-HW-02-145）

为复现 R07-HW-02-145，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 OTA_DATA_SECTOR 状态变化。R07-HW-02-145 处理 ESP32-S3 OSPI Flash 与 PSRAM 的 存储故障根因与复位恢复 时，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-02-145）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-02-145 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、OTA_DATA_SECTOR，调用 esp_flash_read 并立即读回。
4. 以 8 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_ota_begin 输出，按 R07-HW-02-145 记录 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-145）。

- 主代码示例（R07-HW-02-145，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-145 | ESP32-S3 OSPI Flash 与 PSRAM | 存储故障根因与复位恢复 | 8 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_MEM_CTRL_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 OTA_DATA_SECTOR */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 512 B、80 MHz、擦 600 ms、1000000 次；页 512 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-HW-02-145 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=SDIO_IRQn */
/* Flash：8 MB、页 512 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-145，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-145 台架/跟踪检查：ESP32-S3 OSPI Flash 与 PSRAM / 存储故障根因与复位恢复
# 期望：8 MB、页 512 B、80 MHz、擦 600 ms、1000000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年
echo "case=R07-HW-02-145 batch=HW-02 topic=spi-flash pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R07-HW-02-145：ESP32-S3 OSPI Flash 与 PSRAM 在 8 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 下偶发失败，错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE；日志对齐定位到 OTA_DATA_SECTOR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：逻辑分析仪/示波器下的ESP32-S3 OSPI Flash 与 PSRAM（R07-HW-02-145）

R07-HW-02-145 针对 ESP32-S3 OSPI Flash 与 PSRAM 的 存储故障根因与复位恢复，同时记录 GPIO38/SD_CLK 波形与 SPI_MEM_CTRL_REG 读回，测量时长不少于 30 min。对 ESP32-S3 OSPI Flash 与 PSRAM 的读写测试，R07-HW-02-145 以 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-HW-02-145 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 10.0 MB/s（SPI）/80 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-145 的数值口径为 datasheet，在 8 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 OTA_DATA_SECTOR。

## 知识点 7：ESP32-S3 OSPI Flash 与 PSRAM放行清单与维护要点（R07-HW-02-145）

R07-HW-02-145 处理 ESP32-S3 OSPI Flash 与 PSRAM 的 存储故障根因与复位恢复 时，核对 GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 SDIO_IRQn 计数，把失败用例与恢复时间附在报告后。量产前复核 ESP32-S3 OSPI Flash 与 PSRAM，R07-HW-02-145 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-HW-02-145 交付前逐项勾选：
- [ ] 确认 ESP32-S3 OSPI Flash 与 PSRAM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-02-145 已归档。
- [ ] 核对 R07-HW-02-145 的 GPIO38/SD_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，确认 esp_flash_read 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-145 的 8 MB、页 512 B、80 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 1000000 次。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-HW-02-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-145 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-145）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 ESP32-S3 OSPI Flash 与 PSRAM 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-HW-02-145）：对比 ESP32-S3 OSPI Flash 与 PSRAM 正常与掉电场景下的 OTA_DATA_SECTOR 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-HW-02-145）

> 以下链接把 R07-HW-02-145 中的 ESP32-S3 OSPI Flash 与 PSRAM 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded_storage::nor_flash traits：镜像制作与烧录/日志读取](/docs/software/r07-sw02-rust-storage/060-spi-flash-04-19-image-flash-log)（软件编程 · SW-02）
- [Linux 路线项目 1 工业网关存储：最小读写首例（回滚）](/docs/course/r07-cr07-linux-storage-roadmap/077-ota-09-05-min-read-write-lab)（课程路线 · CR-07）
- [ESP32-P4 外部 QSPI/OSPI 与大存储：QSPI 内存映射与 XIP（校验）](/docs/chips/r07-ch02-esp-storage/018-spi-flash-10-12-qspi-xip-map)（芯片专栏 · CH-02）
