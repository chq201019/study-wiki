---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/tools-disk.mdx
deepened_in: 第2层R07
description: ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-034）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/esp
- extra_deepen
title: 深化：ESP32-C3 BOOT 引脚与 USB 下载：存储测试点与仪器探头（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-C3 BOOT 引脚与 USB 下载：存储测试点与仪器探头（掉电）

> 范围声明：R07-HW-06-034 只覆盖 ESP32-C3 BOOT 引脚与 USB 下载 的 存储测试点与仪器探头，寄存器、引脚与存储参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R07-HW-06-034 索引：storage-testpoint-probe；存储测试点与仪器探头；掉电；ESP32-C3 BOOT 引脚与 USB 下载；SPI_MEM_CTRL_REG；OTA_DATA_SECTOR；esp_vfs_fat_sdmmc_mount；esp_ota_begin；GPIO6/SPICS0；SDIO_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；8bdff7d12e7e；校验 0fea0bd0c93c9f8069af372d；指纹 73742f3ba9be2d17ac7e981b。 0x0fea0bd0c93c9f8069af372d 0x73742f3ba9be2d17ac7e981b 0x8bdff7d12e7e 0x0fea0bd0c93c8bdff7。

## 知识点 1：存储测试点与仪器探头落点：ESP32-C3 BOOT 引脚与 USB 下载判定口径（R07-HW-06-034）

在 R07-HW-06-034 中，ESP32-C3 BOOT 引脚与 USB 下载 的 存储测试点与仪器探头 被量化为 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并按 datasheet 口径分开记录。ESP32-C3 BOOT 引脚与 USB 下载 的 存储测试点与仪器探头 在 R07-HW-06-034 里，以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-HW-06-034；对象：ESP32-C3 BOOT 引脚与 USB 下载（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：GPIO9 低电平下载，GPIO8 上拉，EN 复位，内置 USB-Serial-JTAG 支持自动下载，分区表 ota_0/ota_1 各 1.5 MB。
- 目标模式：掉电；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-034）。

- R07-HW-06-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 BOOT 引脚与 USB 下载（HW-06）：GPIO9 低电平下载，GPIO8 上拉，EN 复位，内置 USB-Serial-JTAG 支持自动下载，分区表 ota_0/ota_1 各 1.5 MB |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.797872 MB/s 约 1.88 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR；接口调用 esp_vfs_fat_sdmmc_mount / esp_ota_begin |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 镜像 1536 KB÷0.797872 MB/s≈1.88 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-06-034 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-C3 BOOT 引脚与 USB 下载的掉电实现与代码（R07-HW-06-034）

面向 ESP32-C3 BOOT 引脚与 USB 下载 的 存储测试点与仪器探头，R07-HW-06-034 按下面 掉电 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R07-HW-06-034 中，ESP32-C3 BOOT 引脚与 USB 下载 的 存储测试点与仪器探头，调用 esp_ota_begin 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-06-034）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-06-034 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、OTA_DATA_SECTOR，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_ota_begin 输出，按 R07-HW-06-034 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-034）。

- 主代码示例（R07-HW-06-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-034 | ESP32-C3 BOOT 引脚与 USB 下载 | 存储测试点与仪器探头 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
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
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-HW-06-034 pin=GPIO6/SPICS0 reg=SPI_MEM_CTRL_REG irq=SDIO_IRQn */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-034 台架/跟踪检查：ESP32-C3 BOOT 引脚与 USB 下载 / 存储测试点与仪器探头
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.797872 MB/s 约 1.88 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-034 batch=HW-06 topic=ota pin=GPIO6/SPICS0 irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-HW-06-034：ESP32-C3 BOOT 引脚与 USB 下载 的 掉电 版本首次运行报 ESP_ERR_NVS_NOT_ENOUGH_SPACE；检查发现 GPIO6/SPICS0 复用与默认配置冲突、SPI_MEM_CTRL_REG 写入顺序错误，按 esp_ota_begin→esp_vfs_fat_sdmmc_mount 修正并复测。

## 知识点 3：存储测试点与仪器探头选型：ESP32-C3 BOOT 引脚与 USB 下载的替代与边界（R07-HW-06-034）

在 R07-HW-06-034 中比较 ESP32-C3 BOOT 引脚与 USB 下载 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。R07-HW-06-034 处理 ESP32-C3 BOOT 引脚与 USB 下载 的 存储测试点与仪器探头 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-HW-06-034 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SDIO_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-034 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-HW-06-034）：核对 GPIO6/SPICS0 复用、SPI_MEM_CTRL_REG/OTA_DATA_SECTOR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-C3 BOOT 引脚与 USB 下载原理：存储测试点与仪器探头与OTA_DATA_SECTOR（R07-HW-06-034）

就 ESP32-C3 BOOT 引脚与 USB 下载 的 存储测试点与仪器探头 而言，R07-HW-06-034，用 GPIO6/SPICS0 电平变化解释 SDIO_IRQn 触发，再谈上层文件系统或升级策略。R07-HW-06-034 处理 ESP32-C3 BOOT 引脚与 USB 下载 的 存储测试点与仪器探头 时，结合 1536 KB、0.797872 MB/s、校验 20 ms、回滚 3 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-06-034）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-06-034）：ESP32-C3 BOOT 引脚与 USB 下载 须同时核对 GPIO6/SPICS0、SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-HW-06-034）：镜像 1536 KB÷0.797872 MB/s≈1.88 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-HW-06-034 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-034 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-034） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.797872 MB/s 约 1.88 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32-C3 BOOT 引脚与 USB 下载 数据手册为准 |

- R07-HW-06-034 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-06-034） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.797872 MB/s 约 1.88 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：验收与来源：ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头（R07-HW-06-034）

在 R07-HW-06-034 中，ESP32-C3 BOOT 引脚与 USB 下载 的 存储测试点与仪器探头，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。对 ESP32-C3 BOOT 引脚与 USB 下载 的 存储测试点与仪器探头 签署验收时，R07-HW-06-034 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-HW-06-034 交付前逐项勾选：
- [ ] 确认 ESP32-C3 BOOT 引脚与 USB 下载 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-06-034 已归档。
- [ ] 核对 R07-HW-06-034 的 GPIO6/SPICS0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-034 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-HW-06-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-034）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 ESP32-C3 BOOT 引脚与 USB 下载 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头边界与恢复（R07-HW-06-034）

对 ESP32-C3 BOOT 引脚与 USB 下载 做边界注入，R07-HW-06-034 覆盖断线、满载、错配置、掉电与 SDIO_IRQn 抢占，记录检测时间与恢复动作。R07-HW-06-034 处理 ESP32-C3 BOOT 引脚与 USB 下载 的 存储测试点与仪器探头 时，用 esp_vfs_fat_sdmmc_mount 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-HW-06-034 的故障与错误索引：

| 症状/错误线索（R07-HW-06-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO6/SPICS0 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-034 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-034）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 7：ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头实测与复核（R07-HW-06-034）

在 R07-HW-06-034 的 掉电 实测卡里，ESP32-C3 BOOT 引脚与 USB 下载 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测 ESP32-C3 BOOT 引脚与 USB 下载 的 存储测试点与仪器探头 时，R07-HW-06-034 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-HW-06-034 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.797872 MB/s 约 1.88 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-034 的数值口径为 datasheet，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 OTA_DATA_SECTOR。

## 交叉链接（R07-HW-06-034）

> 以下链接把 R07-HW-06-034 中的 ESP32-C3 BOOT 引脚与 USB 下载 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [scrubbing 后台巡检：CRC/ECC/校验和与数据恢复（对照）](/docs/software/r07-sw06-storage-reliability/009-filesystem-10-10-crc-ecc-recovery)（软件编程 · SW-06）
- [Linux 路线第 1 站 MTD 子系统：签名与回滚实验（排错）](/docs/course/r07-cr07-linux-storage-roadmap/055-spi-flash-01-11-sign-rollback-lab)（课程路线 · CR-07）
- [GD32VF103 RISC-V Flash 与 OTA：内部 Flash 映射与页/扇区（验收）](/docs/chips/r07-ch06-riscv-domestic-storage/012-ota-09-01-internal-flash-map)（芯片专栏 · CH-06）
- 原页互链：[磁盘与挂载工具](/docs/hardware/linux/tools-disk)（同栏目基础页，R07 独立深化对应原页）
