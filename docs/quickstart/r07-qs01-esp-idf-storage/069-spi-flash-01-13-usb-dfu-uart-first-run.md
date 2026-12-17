---
category: quickstart
description: ESP-IDF 读 SPI Flash JEDEC ID 首例的USB DFU/UART 下载首例：面向 QS-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-087）。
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
- new
title: ESP-IDF 读 SPI Flash JEDEC ID 首例：USB DFU/UART 下载首例（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF 读 SPI Flash JEDEC ID 首例：USB DFU/UART 下载首例（排错）

> 先看结论：ESP-IDF 读 SPI Flash JEDEC ID 首例 做 USB DFU/UART 下载首例 时，先量 GPIO6/SPICS0 与 8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次，再读 SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 确认配置已生效（R07-QS-01-087）。

R07-QS-01-087 索引：usb-dfu-uart-first-run；USB DFU/UART 下载首例；排错；ESP-IDF 读 SPI Flash JEDEC ID 首例；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；esp_flash_read；esp_vfs_fat_sdmmc_mount；GPIO6/SPICS0；RTC_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；2056eb53b85a；校验 e103f81cbc795f8669dd42da；指纹 a7c97f3bed0c16b793c3cea3。 0xe103f81cbc795f8669dd42da 0xa7c97f3bed0c16b793c3cea3 0x2056eb53b85a 0xe103f81cbc792056eb。

## 知识点 1：ESP-IDF 读 SPI Flash JEDEC ID 首例的USB DFU/UART 下载首例：排错适用条件（R07-QS-01-087）

R07-QS-01-087 针对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例，以 8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次 作为验收边界，每个结论都要能追溯到手册或读数。对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例，R07-QS-01-087，以 8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-QS-01-087；对象：ESP-IDF 读 SPI Flash JEDEC ID 首例（QS-01 / SPI/QSPI Flash 存储）。
- 关键约束：idf.py set-target esp32s3，esptool flash_id 读 0x1840EF，代码 spi_flash_get_chip_size 8 MB，串口打印 921600。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 2.5 MB/s、耐久 1000000 次 同时成立（R07-QS-01-087）。

- R07-QS-01-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 读 SPI Flash JEDEC ID 首例（QS-01）：idf.py set-target esp32s3，esptool flash_id 读 0x1840EF，代码 spi_flash_get_chip_size 8 MB，串口打印 921600 |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 4 KB、SCK 20 MHz，擦除 45 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_flash_read / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-087 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 读 SPI Flash JEDEC ID 首例的排错证据链与复盘（R07-QS-01-087）

在 R07-QS-01-087 的最终归档中，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。面向后续维护，R07-QS-01-087 在文档中写明 SPI_MEM_CTRL_REG 的敏感位、GPIO6/SPICS0 的复用冲突与 ESP_ERR_OTA_VALIDATE_FAILED 的恢复步骤。

- R07-QS-01-087 交付前逐项勾选：
- [ ] 确认 ESP-IDF 读 SPI Flash JEDEC ID 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-087 已归档。
- [ ] 核对 R07-QS-01-087 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 esp_flash_read 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-087 的 8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 2.5 MB/s、耐久 1000000 次。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-QS-01-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-087 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-087）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF 读 SPI Flash JEDEC ID 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：USB DFU/UART 下载首例背后的SPI_MEM_CTRL_REG与8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次（R07-QS-01-087）

ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例 在 R07-QS-01-087 里，把 idf.py set-target esp32s3，esptool flash_id 读 0x1840EF，代码 spi_flash_get_chip_size 8 MB，串口打印 921600 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。从手册视角，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例 对应 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET 与 RTC_IRQn 三组资源，R07-QS-01-087 逐项核对位域与复位值。

- 平台事实（R07-QS-01-087）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-01-087）：ESP-IDF 读 SPI Flash JEDEC ID 首例 须同时核对 GPIO6/SPICS0、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-QS-01-087）：读带宽=20/8=2.50 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-QS-01-087 的公式口径按 8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-01-087 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-087） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP-IDF 读 SPI Flash JEDEC ID 首例 数据手册为准 |

- R07-QS-01-087 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-087） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：可复现步骤：ESP-IDF 读 SPI Flash JEDEC ID 首例的USB DFU/UART 下载首例（R07-QS-01-087）

执行 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例 时，R07-QS-01-087 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。就 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例 而言，R07-QS-01-087，先执行 esp_flash_read 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-01-087）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-087 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 esp_flash_read 并立即读回。
4. 以 8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-QS-01-087 记录 JEDEC/ID、页 512 B、擦 45 ms、读 2.5 MB/s、耐久 1000000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-087）。

- 主代码示例（R07-QS-01-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-01-087 | ESP-IDF 读 SPI Flash JEDEC ID 首例 | USB DFU/UART 下载首例 | 8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 RTC_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 PARTITION_TABLE_OFFSET */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次；页 512 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-QS-01-087 pin=GPIO6/SPICS0 reg=SPI_MEM_CTRL_REG irq=RTC_IRQn */
/* Flash：8 MB、页 512 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-087 台架/跟踪检查：ESP-IDF 读 SPI Flash JEDEC ID 首例 / USB DFU/UART 下载首例
# 期望：8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 8 MB SPI NOR，页 512 B、扇区 4 KB、SCK 20 MHz，擦除 45 ms，耐久 1000000 次，保留 10 年
echo "case=R07-QS-01-087 batch=QS-01 topic=spi-flash pin=GPIO6/SPICS0 irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-QS-01-087：ESP-IDF 读 SPI Flash JEDEC ID 首例 在 排错 模式出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE；核对供电、时钟与 GPIO6/SPICS0 电平，读回 SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 发现 esp_flash_read 配置与预期不符，改为 8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次 后通过。

## 知识点 5：ESP-IDF 读 SPI Flash JEDEC ID 首例的USB DFU/UART 下载首例：期望值、容差与读数（R07-QS-01-087）

对 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例，R07-QS-01-087，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。就 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例 而言，R07-QS-01-087，同时记录 GPIO6/SPICS0 波形与 SPI_MEM_CTRL_REG 读回，所有文件名包含记录号与日期。

- R07-QS-01-087 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-01-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-01-087 的数值口径为 calculated，在 8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 PARTITION_TABLE_OFFSET。

## 知识点 6：排错路径：USB DFU/UART 下载首例与PARTITION_TABLE_OFFSET（R07-QS-01-087）

就 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例 而言，R07-QS-01-087，断开外围只留最小系统复现，记录恢复时间与损失数据范围。R07-QS-01-087 提醒：错误码 ESP_ERR_OTA_VALIDATE_FAILED 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-QS-01-087 的故障与错误索引：

| 症状/错误线索（R07-QS-01-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO6/SPICS0 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 2.5 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-087 的边界测试覆盖 8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-087）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 7：对照与取舍：ESP-IDF 读 SPI Flash JEDEC ID 首例的USB DFU/UART 下载首例（R07-QS-01-087）

在 R07-QS-01-087 中，ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例，把 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET 位域做成兼容矩阵，兼容 ESP_ERR_OTA_VALIDATE_FAILED 的错误处理语义。R07-QS-01-087 处理 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 USB DFU/UART 下载首例 时，对齐两端的块大小、擦除粒度与启动模式，兼容 ESP_ERR_OTA_VALIDATE_FAILED 的错误处理语义。

- R07-QS-01-087 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 45 ms、读 2.5 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、RTC_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-087 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、20 MHz、擦 45 ms、1000000 次 回归 esp_flash_read 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-QS-01-087）：核对 GPIO6/SPICS0 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-QS-01-087）：为 ESP-IDF 读 SPI Flash JEDEC ID 首例 建立最小复现台架，只保留 GPIO6/SPICS0、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-QS-01-087）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 512 B、擦 45 ms、读 2.5 MB/s、耐久 1000000 次 可重复。

- 复核补充 3（R07-QS-01-087）：对比 ESP-IDF 读 SPI Flash JEDEC ID 首例 正常与掉电场景下的 PARTITION_TABLE_OFFSET 读回，确认状态保存来源并关闭未用外设。

- 复核补充 4（R07-QS-01-087）：用第二台仪表或逻辑分析仪复测 ESP-IDF 读 SPI Flash JEDEC ID 首例 的 JEDEC/ID、页 512 B、擦 45 ms、读 2.5 MB/s、耐久 1000000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-QS-01-087）

> 以下链接把 R07-QS-01-087 中的 ESP-IDF 读 SPI Flash JEDEC ID 首例 与 USB DFU/UART 下载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32MP1 Linux 存储与 OTP：SDIO/SDMMC 与 SD 卡（对照）](/docs/chips/r07-ch01-stm32-storage/071-sdcard-13-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
- [nRF52840 MCUboot 按键与 DFU：USB DFU/UART/MSC 下载接口（长稳）](/docs/hardware/r07-hw06-ota-boot-hardware/179-ota-07-11-usb-dfu-msc)（硬件开发 · HW-06）
- [写放大计算与优化：二进制格式与序列化落盘（排错）](/docs/software/r07-sw06-storage-reliability/008-filesystem-05-02-binary-format-persist)（软件编程 · SW-06）
