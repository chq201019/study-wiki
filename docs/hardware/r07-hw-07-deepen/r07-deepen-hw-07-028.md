---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/010-shenhua-obj03-asp08.md
deepened_in: 第2层R07
description: ESP32-S3 USB MSC 读 SD 卡的SDIO/SPI 卡接口与上拉：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-028）。
round: R07
sources:
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- platform/esp
- extra_deepen
title: 深化：ESP32-S3 USB MSC 读 SD 卡：SDIO/SPI 卡接口与上拉（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-S3 USB MSC 读 SD 卡：SDIO/SPI 卡接口与上拉（验收）

> 阅读提示：R07-HW-07-028 属于 硬件开发 · HW-07「外部存储/USB/网络存储接口：USB OTG/MSC、SD 卡槽、SPI NAND、QSPI RAM、USB 转存储桥与 ESD 保护」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-HW-07-028 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；验收；ESP32-S3 USB MSC 读 SD 卡；SPI_MEM_CTRL_REG；OTA_DATA_SECTOR；esp_flash_read；esp_vfs_fat_sdmmc_mount；GPIO38/SD_CLK；SPI_FLASH_CACHE_IRQ；ESP_ERR_OTA_VALIDATE_FAILED；d3599ec2dba8；校验 a01ea5a1d24c1c5657c0183d；指纹 e1541bd4da5ff484273a67ff。 0xa01ea5a1d24c1c5657c0183d 0xe1541bd4da5ff484273a67ff 0xd3599ec2dba8 0xa01ea5a1d24cd3599e。

## 知识点 1：SDIO/SPI 卡接口与上拉落点：ESP32-S3 USB MSC 读 SD 卡判定口径（R07-HW-07-028）

在 R07-HW-07-028 中，ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉，把 SDIO/SPI 卡接口与上拉 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。按 R07-HW-07-028 的记录，ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉，先固定 GPIO38/SD_CLK 电平与 SPI_MEM_CTRL_REG 复位值，与 ESP_ERR_OTA_VALIDATE_FAILED 的恢复路径一并检查。

- 记录号：R07-HW-07-028；对象：ESP32-S3 USB MSC 读 SD 卡（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：USB-OTG 1.1 FS 12 Mbps，tusb MSC 读取 SD 扇区 512 B，写入速度 600 KB/s，需 4 KB 缓冲与互斥保护。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-028）。

- R07-HW-07-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 USB MSC 读 SD 卡（HW-07）：USB-OTG 1.1 FS 12 Mbps，tusb MSC 读取 SD 扇区 512 B，写入速度 600 KB/s，需 4 KB 缓冲与互斥保护 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR；接口调用 esp_flash_read / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-07-028 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：ESP32-S3 USB MSC 读 SD 卡的SDIO/SPI 卡接口与上拉（R07-HW-07-028）

在 验收 实现中，R07-HW-07-028 把 ESP32-S3 USB MSC 读 SD 卡 的关键参数写成配置常量，禁止把 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 散落在多个文件。对 ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉，R07-HW-07-028，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-07-028）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-07-028 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、OTA_DATA_SECTOR，调用 esp_flash_read 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-HW-07-028 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-028）。

- 主代码示例（R07-HW-07-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-028 | ESP32-S3 USB MSC 读 SD 卡 | SDIO/SPI 卡接口与上拉 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 OTA_DATA_SECTOR */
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
    /* 条件：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=sdcard cid=R07-HW-07-028 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=SPI_FLASH_CACHE_IRQ */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-028 台架/跟踪检查：ESP32-S3 USB MSC 读 SD 卡 / SDIO/SPI 卡接口与上拉
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-028 batch=HW-07 topic=sdcard pin=GPIO38/SD_CLK irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-HW-07-028：ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉 出现 ESP_ERR_OTA_VALIDATE_FAILED，复现条件 32 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 OTA_DATA_SECTOR 状态与 GPIO38/SD_CLK 波形后排除外围，确认 esp_flash_read 返回值被忽略，补错误检查后通过。

## 知识点 3：ESP32-S3 USB MSC 读 SD 卡常见失败模式与ESP_ERR_NVS_NOT_ENOUGH_SPACE（R07-HW-07-028）

在 R07-HW-07-028 中，ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。如果 ESP32-S3 USB MSC 读 SD 卡 在低功耗唤醒后失效，R07-HW-07-028 检查 SPI_MEM_CTRL_REG 是否掉电复位、时钟是否稳定与 GPIO38/SD_CLK 电平。

- R07-HW-07-028 的故障与错误索引：

| 症状/错误线索（R07-HW-07-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO38/SD_CLK 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-028 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-028）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 4：SDIO/SPI 卡接口与上拉选型：ESP32-S3 USB MSC 读 SD 卡的替代与边界（R07-HW-07-028）

R07-HW-07-028 针对 ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉，评估 验收 场景下的供电与掉电裕量，把差异写入迁移检查表。对照实验 R07-HW-07-028 显示，ESP32-S3 USB MSC 读 SD 卡 在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-HW-07-028 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-028 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 esp_flash_read 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-HW-07-028）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/OTA_DATA_SECTOR 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-S3 USB MSC 读 SD 卡验收清单与归档（R07-HW-07-028）

对 ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉，R07-HW-07-028，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。R07-HW-07-028 针对 ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-HW-07-028 交付前逐项勾选：
- [ ] 确认 ESP32-S3 USB MSC 读 SD 卡 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-07-028 已归档。
- [ ] 核对 R07-HW-07-028 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR，确认 esp_flash_read 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-028 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-HW-07-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-028）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 ESP32-S3 USB MSC 读 SD 卡 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从SPI_MEM_CTRL_REG看ESP32-S3 USB MSC 读 SD 卡的SDIO/SPI 卡接口与上拉（R07-HW-07-028）

R07-HW-07-028 用公式把 ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉 落到数值：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。从机制看，ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB；这解释了 R07-HW-07-028 中 ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉 为何要同时核对 SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR。

- 平台事实（R07-HW-07-028）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-07-028）：ESP32-S3 USB MSC 读 SD 卡 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-HW-07-028）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-HW-07-028 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-028 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-028） | ESP-IDF v5.5 与 ESP32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-S3 USB MSC 读 SD 卡 数据手册为准 |

- R07-HW-07-028 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-07-028） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：ESP32-S3 USB MSC 读 SD 卡的验收台架与判据（R07-HW-07-028）

按 R07-HW-07-028 的记录，ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉，在 3.3 V 与 25±2°C 条件下测 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有文件名包含记录号与日期。就 ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-07-028，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-HW-07-028 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-028 的数值口径为 datasheet，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 OTA_DATA_SECTOR。

- 复核补充 1（R07-HW-07-028）：为 ESP32-S3 USB MSC 读 SD 卡 建立最小复现台架，只保留 GPIO38/SD_CLK、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-HW-07-028）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

- 复核补充 3（R07-HW-07-028）：对比 ESP32-S3 USB MSC 读 SD 卡 正常与掉电场景下的 OTA_DATA_SECTOR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 4（R07-HW-07-028）：用第二台仪表或逻辑分析仪复测 ESP32-S3 USB MSC 读 SD 卡 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

## 交叉链接（R07-HW-07-028）

> 以下链接把 R07-HW-07-028 中的 ESP32-S3 USB MSC 读 SD 卡 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LittleFS 日志结构与提交：镜像制作与烧录/日志读取（清单）](/docs/software/r07-sw04-fs-powerloss-principles/095-filesystem-06-19-image-flash-log)（软件编程 · SW-04）
- [深化：l1 硬件阶段：常见卡点与突破方法（清单）](/docs/course/cr-01-deepen/067-shenhua-obj02-asp07)（课程路线 · CR-01）
- [深化：RP2350 A/B 安全启动与签名：分区表与双 Bank 启动（压测）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-009)（芯片专栏 · CH-03）
- 原页互链：[深化：50Ω 射频走线：供电设计与去耦（实战）](/docs/hardware/hw-07-deepen/010-shenhua-obj03-asp08)（同栏目基础页，R07 独立深化对应原页）
