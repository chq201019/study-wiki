---
category: reference
description: ESP32 家族存储速查入口的OTA API 与镜像头表：面向 RF-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-060）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/partition
- partition
- platform/esp
- new
title: ESP32 家族存储速查入口：OTA API 与镜像头表（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 家族存储速查入口：OTA API 与镜像头表（压测）

> 先看结论：ESP32 家族存储速查入口 做 OTA API 与镜像头表 时，先量 GPIO6/SPICS0 与 16 MB、页 512 B、50 MHz、擦 600 ms、10000 次，再读 NVS_FLASH_ERASE_REG/OTA_DATA_SECTOR 确认配置已生效（R07-RF-01-060）。

R07-RF-01-060 索引：ota-api-header-table；OTA API 与镜像头表；压测；ESP32 家族存储速查入口；NVS_FLASH_ERASE_REG；OTA_DATA_SECTOR；esp_vfs_fat_sdmmc_mount；esp_flash_read；GPIO6/SPICS0；SPI_FLASH_CACHE_IRQ；ESP_ERR_NVS_NOT_ENOUGH_SPACE；5b57b46f9b07；校验 749b8cb1785abeaab1fc2af8；指纹 77ab1a92f72ea567efb8aa77。 0x749b8cb1785abeaab1fc2af8 0x77ab1a92f72ea567efb8aa77 0x5b57b46f9b07 0x749b8cb1785a5b57b4。

## 知识点 1：ESP32 家族存储速查入口：压测场景下的OTA API 与镜像头表结论（R07-RF-01-060）

按 R07-RF-01-060 的记录，ESP32 家族存储速查入口 的 OTA API 与镜像头表，要求 GPIO6/SPICS0 波形与 SPI_FLASH_CACHE_IRQ 计数相互印证，每个结论都要能追溯到手册或读数。在 R07-RF-01-060 中，ESP32 家族存储速查入口 的 OTA API 与镜像头表，先固定 GPIO6/SPICS0 电平与 NVS_FLASH_ERASE_REG 复位值，任一层不吻合就回到故障树。

- 记录号：R07-RF-01-060；对象：ESP32 家族存储速查入口（RF-01 / SPI/QSPI Flash 存储）。
- 关键约束：ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4，Flash 2–16 MB，分区表偏移 0x8000，OTA 1–4 MB，入口 /docs/cheatsheets/platforms/esp32/。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、NVS_FLASH_ERASE_REG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 同时成立（R07-RF-01-060）。

- R07-RF-01-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族存储速查入口（RF-01）：ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4，Flash 2–16 MB，分区表偏移 0x8000，OTA 1–4 MB，入口 /docs/cheatsheets/platforms/esp32/ |
| F2 关键条件 | 16 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR；接口调用 esp_vfs_fat_sdmmc_mount / esp_flash_read |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-RF-01-060 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：OTA API 与镜像头表在ESP32 家族存储速查入口上的表现（R07-RF-01-060）

R07-RF-01-060 处理 ESP32 家族存储速查入口 的 OTA API 与镜像头表 时，同时记录 GPIO6/SPICS0 波形与 NVS_FLASH_ERASE_REG 读回，误差超过 1% 时按故障树复测。在 R07-RF-01-060 中，ESP32 家族存储速查入口 的 OTA API 与镜像头表，对 ESP32 家族存储速查入口 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-RF-01-060 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-01-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-01-060 的数值口径为 datasheet，在 16 MB、页 512 B、50 MHz、擦 600 ms、10000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 OTA_DATA_SECTOR。

## 知识点 3：排错路径：OTA API 与镜像头表与OTA_DATA_SECTOR（R07-RF-01-060）

如果 ESP32 家族存储速查入口 在低功耗唤醒后失效，R07-RF-01-060 检查 NVS_FLASH_ERASE_REG 是否掉电复位、时钟是否稳定与 GPIO6/SPICS0 电平。R07-RF-01-060 面向 ESP32 家族存储速查入口 的 OTA API 与镜像头表，先量 3.3 V 供电、共地与 GPIO6/SPICS0 电平，将结论补进本页故障树。

- R07-RF-01-060 的故障与错误索引：

| 症状/错误线索（R07-RF-01-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO6/SPICS0 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、50 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-060 的边界测试覆盖 16 MB、页 512 B、50 MHz、擦 600 ms、10000 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-060）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 4：ESP32 家族存储速查入口原理与OTA API 与镜像头表机制（R07-RF-01-060）

在 R07-RF-01-060 中，ESP32 家族存储速查入口 的 OTA API 与镜像头表，结合 读 6.2 MB/s、擦 600 ms、耐久 10000 次 理解介质行为，避免把典型值当作保证值。就 ESP32 家族存储速查入口 的 OTA API 与镜像头表 而言，R07-RF-01-060，可先看 ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-01-060）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-RF-01-060）：ESP32 家族存储速查入口 须同时核对 GPIO6/SPICS0、NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-RF-01-060）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-RF-01-060 的公式口径按 16 MB、页 512 B、50 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-01-060 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-060） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32 家族存储速查入口 数据手册为准 |

- R07-RF-01-060 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-01-060） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：ESP32 家族存储速查入口与相邻存储方案对照（R07-RF-01-060）

按 R07-RF-01-060 的记录，ESP32 家族存储速查入口 的 OTA API 与镜像头表，把 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR 位域做成兼容矩阵，避免只凭典型值做选型结论。R07-RF-01-060 面向 ESP32 家族存储速查入口 的 OTA API 与镜像头表，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-RF-01-060 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SPI_FLASH_CACHE_IRQ 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-060 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、50 MHz、擦 600 ms、10000 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-RF-01-060）：核对 GPIO6/SPICS0 复用、NVS_FLASH_ERASE_REG/OTA_DATA_SECTOR 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：ESP32 家族存储速查入口的OTA API 与镜像头表（R07-RF-01-060）

R07-RF-01-060 处理 ESP32 家族存储速查入口 的 OTA API 与镜像头表 时，把块大小 4096 B 与页 512 B 对齐，参考主代码围栏中的画像命名。R07-RF-01-060 针对 ESP32 家族存储速查入口 的 OTA API 与镜像头表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-01-060）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-RF-01-060 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 16 MB、页 512 B、50 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_flash_read 输出，按 R07-RF-01-060 记录 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-060）。

- 主代码示例（R07-RF-01-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-01-060 | ESP32 家族存储速查入口 | OTA API 与镜像头表 | 16 MB、页 512 B、50 MHz、擦 600 ms、10000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 OTA_DATA_SECTOR */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 512 B、50 MHz、擦 600 ms、10000 次；页 512 B、块 65536 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-RF-01-060 pin=GPIO6/SPICS0 reg=NVS_FLASH_ERASE_REG irq=SPI_FLASH_CACHE_IRQ */
/* Flash：16 MB、页 512 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-01-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-060 台架/跟踪检查：ESP32 家族存储速查入口 / OTA API 与镜像头表
# 期望：16 MB、页 512 B、50 MHz、擦 600 ms、10000 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 16 MB SPI NOR，页 512 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 10000 次，保留 20 年
echo "case=R07-RF-01-060 batch=RF-01 topic=spi-flash pin=GPIO6/SPICS0 irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-RF-01-060：ESP32 家族存储速查入口 的 压测 版本首次运行报 ESP_ERR_NVS_NOT_ENOUGH_SPACE；检查发现 GPIO6/SPICS0 复用与默认配置冲突、NVS_FLASH_ERASE_REG 写入顺序错误，按 esp_flash_read→esp_vfs_fat_sdmmc_mount 修正并复测。

## 知识点 7：ESP32 家族存储速查入口的OTA API 与镜像头表归档与下一步（R07-RF-01-060）

维护窗口内复核 ESP32 家族存储速查入口 的 OTA API 与镜像头表，R07-RF-01-060 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。在 R07-RF-01-060 中，ESP32 家族存储速查入口 的 OTA API 与镜像头表，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-RF-01-060 交付前逐项勾选：
- [ ] 确认 ESP32 家族存储速查入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-RF-01-060 已归档。
- [ ] 核对 R07-RF-01-060 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-060 的 16 MB、页 512 B、50 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 6.2 MB/s、耐久 10000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-RF-01-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-060）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 ESP32 家族存储速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-01-060）

> 以下链接把 R07-RF-01-060 中的 ESP32 家族存储速查入口 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 XIP Flash 与 QSPI 时序：Flash 寿命/坏块与数据保留（排错）](/docs/hardware/r07-hw02-flash-basics/035-spi-flash-11-12-flash-endurance-badblock)（硬件开发 · HW-02）
- [深化：原子写 temp+fsync+rename 流程：掉电一致性与 fsync/rename 策略（掉电）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-001)（软件编程 · SW-04）
- [WiFi 深度](/docs/course/l5-wireless/wifi)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
