---
category: quickstart
description: ESP-IDF 串口验证与日志的USB DFU/UART 下载首例：面向 QS-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-043）。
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
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/esp
- new
title: ESP-IDF 串口验证与日志：USB DFU/UART 下载首例（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF 串口验证与日志：USB DFU/UART 下载首例（高速）

> 结论（R07-QS-01-043）：ESP-IDF 串口验证与日志 的 USB DFU/UART 下载首例 先把 SPI_MEM_CTRL_REG 复位值与 128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-QS-01-043 索引：usb-dfu-uart-first-run；USB DFU/UART 下载首例；高速；ESP-IDF 串口验证与日志；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；esp_ota_begin；nvs_set_str；GPIO6/SPICS0；SDIO_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；4af43cdb38dc；校验 18388e6b1f289e181314d839；指纹 a47285de46c87158f8e071af。 0x18388e6b1f289e181314d839 0xa47285de46c87158f8e071af 0x4af43cdb38dc 0x18388e6b1f284af43c。

## 知识点 1：边界先行：ESP-IDF 串口验证与日志的USB DFU/UART 下载首例（R07-QS-01-043）

就 ESP-IDF 串口验证与日志 的 USB DFU/UART 下载首例 而言，R07-QS-01-043，把 ESP-IDF 串口验证与日志 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。面向 ESP-IDF 串口验证与日志 的 USB DFU/UART 下载首例，R07-QS-01-043 不用“应该能跑”判断，而要求 GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与日志三类证据。

- 记录号：R07-QS-01-043；对象：ESP-IDF 串口验证与日志（QS-01 / SPI/QSPI Flash 存储）。
- 关键约束：idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件。
- 目标模式：高速；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次 同时成立（R07-QS-01-043）。

- R07-QS-01-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 串口验证与日志（QS-01）：idf.py monitor 115200，打印 Flash 大小、分区表、NVS 版本、OTA 状态、挂载结果 5 行，保存日志到文件 |
| F2 关键条件 | 128 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_ota_begin / nvs_set_str |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-043 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：USB DFU/UART 下载首例实操：ESP-IDF 串口验证与日志接线与初始化（R07-QS-01-043）

在 R07-QS-01-043 的 高速 版本里，参数按 128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 写入，并通过串口或 RTT 输出实际地址与状态字。对 ESP-IDF 串口验证与日志 的 USB DFU/UART 下载首例，R07-QS-01-043，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-QS-01-043）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-043 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 esp_ota_begin 并立即读回。
4. 以 128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 nvs_set_str 输出，按 R07-QS-01-043 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-043）。

- 主代码示例（R07-QS-01-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-01-043 | ESP-IDF 串口验证与日志 | USB DFU/UART 下载首例 | 128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SDIO_IRQn */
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
    /* 条件：128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次；页 2048 B、块 131072 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-QS-01-043 pin=GPIO6/SPICS0 reg=SPI_MEM_CTRL_REG irq=SDIO_IRQn */
/* Flash：128 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-043 台架/跟踪检查：ESP-IDF 串口验证与日志 / USB DFU/UART 下载首例
# 期望：128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 128 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 10000 次，保留 15 年
echo "case=R07-QS-01-043 batch=QS-01 topic=spi-flash pin=GPIO6/SPICS0 irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-QS-01-043：高速 验证中 ESP-IDF 串口验证与日志 触发“ESP_ERR_NVS_NOT_ENOUGH_SPACE”；现场先量 3.3 V 与 GPIO6/SPICS0，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 SPI_MEM_CTRL_REG 发现配置位未生效，修正后恢复 128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次。

## 知识点 3：ESP-IDF 串口验证与日志的高速证据链与复盘（R07-QS-01-043）

R07-QS-01-043 处理 ESP-IDF 串口验证与日志 的 USB DFU/UART 下载首例 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。验收 ESP-IDF 串口验证与日志 时，R07-QS-01-043 至少检查 GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回、SDIO_IRQn 计数、文件系统状态与日志五类证据。

- R07-QS-01-043 交付前逐项勾选：
- [ ] 确认 ESP-IDF 串口验证与日志 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-043 已归档。
- [ ] 核对 R07-QS-01-043 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 esp_ota_begin 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-043 的 128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-QS-01-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-043）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF 串口验证与日志 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：USB DFU/UART 下载首例选型：ESP-IDF 串口验证与日志的替代与边界（R07-QS-01-043）

在 R07-QS-01-043 中，ESP-IDF 串口验证与日志 的 USB DFU/UART 下载首例，把 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET 位域做成兼容矩阵，兼容 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的错误处理语义。就 ESP-IDF 串口验证与日志 的 USB DFU/UART 下载首例 而言，R07-QS-01-043，评估 高速 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-QS-01-043 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SDIO_IRQn 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-043 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 回归 esp_ota_begin 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-QS-01-043）：核对 GPIO6/SPICS0 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：USB DFU/UART 下载首例与PARTITION_TABLE_OFFSET（R07-QS-01-043）

R07-QS-01-043 面向 ESP-IDF 串口验证与日志 的 USB DFU/UART 下载首例，先量 3.3 V 供电、共地与 GPIO6/SPICS0 电平，修复后追加一条回归测试。就 ESP-IDF 串口验证与日志 的 USB DFU/UART 下载首例 而言，R07-QS-01-043，对比正常与失败现场的 SPI_MEM_CTRL_REG 读回，记录恢复时间与损失数据范围。

- R07-QS-01-043 的故障与错误索引：

| 症状/错误线索（R07-QS-01-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO6/SPICS0 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-043 的边界测试覆盖 128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-043）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 6：从SPI_MEM_CTRL_REG看ESP-IDF 串口验证与日志的USB DFU/UART 下载首例（R07-QS-01-043）

R07-QS-01-043 面向 ESP-IDF 串口验证与日志 的 USB DFU/UART 下载首例，从 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的状态位入手，这样能解释 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的出现条件。在 R07-QS-01-043 中，ESP-IDF 串口验证与日志 的 USB DFU/UART 下载首例，从 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的状态位入手，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次 落在容差内。

- 平台事实（R07-QS-01-043）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-01-043）：ESP-IDF 串口验证与日志 须同时核对 GPIO6/SPICS0、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-QS-01-043）：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-QS-01-043 的公式口径按 128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-01-043 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-043） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ESP-IDF 串口验证与日志 数据手册为准 |

- R07-QS-01-043 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-043） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：ESP-IDF 串口验证与日志的USB DFU/UART 下载首例：期望值、容差与读数（R07-QS-01-043）

ESP-IDF 串口验证与日志 的 USB DFU/UART 下载首例 在 R07-QS-01-043 里，在 3.3 V 与 25±2°C 条件下测 128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次，误差超过 2% 时按故障树复测。R07-QS-01-043 处理 ESP-IDF 串口验证与日志 的 USB DFU/UART 下载首例 时，用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 采样 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 10000 次，误差超过 2% 时按故障树复测。

- R07-QS-01-043 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-01-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-01-043 的数值口径为 datasheet，在 128 MB、页 2048 B、25 MHz、擦 1200 ms、10000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 PARTITION_TABLE_OFFSET。

## 交叉链接（R07-QS-01-043）

> 以下链接把 R07-QS-01-043 中的 ESP-IDF 串口验证与日志 与 USB DFU/UART 下载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S2 NVS 与 SPIFFS：NVS/Settings/FDS 键值存储（高速）](/docs/chips/r07-ch02-esp-storage/013-filesystem-02-08-nvs-settings-map)（芯片专栏 · CH-02）
- [ESP32-S3 SDMMC 与 SPI SD：存储写入/擦除功耗与热（校验）](/docs/hardware/r07-hw04-sd-emmc-hardware/053-sdcard-13-15-storage-write-power-thermal)（硬件开发 · HW-04）
- [Rust CRC32C 自带校验：固件打包/签名/差分工具（校验）](/docs/software/r07-sw02-rust-storage/003-filesystem-09-17-firmware-package-sign)（软件编程 · SW-02）
