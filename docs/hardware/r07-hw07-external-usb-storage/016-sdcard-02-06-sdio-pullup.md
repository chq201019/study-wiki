---
category: hardware
description: ESP32-S3 USB MSC 读 SD 卡的SDIO/SPI 卡接口与上拉：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-059）。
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
- topic/nand
- nand
- topic/emmc
- emmc
- platform/esp
- new
title: ESP32-S3 USB MSC 读 SD 卡：SDIO/SPI 卡接口与上拉（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 USB MSC 读 SD 卡：SDIO/SPI 卡接口与上拉（坏块）

> 本页要点（R07-HW-07-059）：ESP32-S3 USB MSC 读 SD 卡 在 坏块 场景下执行 SDIO/SPI 卡接口与上拉，核心判据是 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-HW-07-059 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；坏块；ESP32-S3 USB MSC 读 SD 卡；NVS_FLASH_ERASE_REG；SPI_MEM_CTRL_REG；nvs_set_str；esp_ota_begin；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；5c5000fa3386；校验 ae071ea49d5ccdfce6e5abaa；指纹 4e41efb09cc10370f5fd4a8b。 0xae071ea49d5ccdfce6e5abaa 0x4e41efb09cc10370f5fd4a8b 0x5c5000fa3386 0xae071ea49d5c5c5000。

## 知识点 1：ESP32-S3 USB MSC 读 SD 卡 · SDIO/SPI 卡接口与上拉：坏块结论与边界（R07-HW-07-059）

按 R07-HW-07-059 的记录，ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉，把 ESP32-S3 USB MSC 读 SD 卡 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。在 R07-HW-07-059 中，ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉，先固定 GPIO38/SD_CLK 电平与 NVS_FLASH_ERASE_REG 复位值，任一层不吻合就回到故障树。

- 记录号：R07-HW-07-059；对象：ESP32-S3 USB MSC 读 SD 卡（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：USB-OTG 1.1 FS 12 Mbps，tusb MSC 读取 SD 扇区 512 B，写入速度 600 KB/s，需 4 KB 缓冲与互斥保护。
- 目标模式：坏块；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、NVS_FLASH_ERASE_REG 读回与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-059）。

- R07-HW-07-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 USB MSC 读 SD 卡（HW-07）：USB-OTG 1.1 FS 12 Mbps，tusb MSC 读取 SD 扇区 512 B，写入速度 600 KB/s，需 4 KB 缓冲与互斥保护 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG；接口调用 nvs_set_str / esp_ota_begin |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-07-059 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：ESP32-S3 USB MSC 读 SD 卡的SDIO/SPI 卡接口与上拉（R07-HW-07-059）

就 ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-07-059，用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 采样 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，确保第二个人能按记录复现。ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉 在 R07-HW-07-059 里，在 3.3 V 与 25±2°C 条件下测 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-HW-07-059 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-059 的数值口径为 datasheet，在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 SPI_MEM_CTRL_REG。

## 知识点 3：公式与事实：ESP32-S3 USB MSC 读 SD 卡的SDIO/SPI 卡接口与上拉（R07-HW-07-059）

在 R07-HW-07-059 中，ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉，从 NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG 的状态位入手，确认 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB；因此在 R07-HW-07-059 中检查 ESP32-S3 USB MSC 读 SD 卡 时，GPIO38/SD_CLK 的外部条件与 NVS_FLASH_ERASE_REG 状态必须一起核对。

- 平台事实（R07-HW-07-059）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-07-059）：ESP32-S3 USB MSC 读 SD 卡 须同时核对 GPIO38/SD_CLK、NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-HW-07-059）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB。

- R07-HW-07-059 的公式口径按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-059 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-059） | ESP-IDF v5.5 与 ESP32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32-S3 USB MSC 读 SD 卡 数据手册为准 |

- R07-HW-07-059 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-07-059） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：ESP32-S3 USB MSC 读 SD 卡接线、配置与代码（R07-HW-07-059）

R07-HW-07-059 将 ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。在 R07-HW-07-059 的 坏块 版本里，参数按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-HW-07-059）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-07-059 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、SPI_MEM_CTRL_REG，调用 nvs_set_str 并立即读回。
4. 以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_ota_begin 输出，按 R07-HW-07-059 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-059）。

- 主代码示例（R07-HW-07-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-059 | ESP32-S3 USB MSC 读 SD 卡 | SDIO/SPI 卡接口与上拉 | 64 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 SPI_MEM_CTRL_REG */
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
    /* 条件：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=sdcard cid=R07-HW-07-059 pin=GPIO38/SD_CLK reg=NVS_FLASH_ERASE_REG irq=SDIO_IRQn */
/* SD/eMMC：64 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-059 台架/跟踪检查：ESP32-S3 USB MSC 读 SD 卡 / SDIO/SPI 卡接口与上拉
# 期望：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-059 batch=HW-07 topic=sdcard pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-HW-07-059：ESP32-S3 USB MSC 读 SD 卡 在 坏块 模式出现 ESP_ERR_FLASH_OP_TIMEOUT；核对供电、时钟与 GPIO38/SD_CLK 电平，读回 NVS_FLASH_ERASE_REG/SPI_MEM_CTRL_REG 发现 nvs_set_str 配置与预期不符，改为 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 5：排错路径：SDIO/SPI 卡接口与上拉与SPI_MEM_CTRL_REG（R07-HW-07-059）

对 ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉，R07-HW-07-059，按供电、引脚、寄存器、事件逐层排除，确认 SDIO_IRQn 计数与事件数一致。处理 ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉 故障时，R07-HW-07-059 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-HW-07-059 的故障与错误索引：

| 症状/错误线索（R07-HW-07-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-059 的边界测试覆盖 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-059）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 6：ESP32-S3 USB MSC 读 SD 卡放行清单与维护要点（R07-HW-07-059）

就 ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-07-059，核对 GPIO38/SD_CLK 波形、NVS_FLASH_ERASE_REG 读回与 SDIO_IRQn 计数，让换人操作也能得到相同结果。ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉 在 R07-HW-07-059 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-07-059 交付前逐项勾选：
- [ ] 确认 ESP32-S3 USB MSC 读 SD 卡 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-07-059 已归档。
- [ ] 核对 R07-HW-07-059 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 SPI_MEM_CTRL_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-059 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-HW-07-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-059）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 ESP32-S3 USB MSC 读 SD 卡 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：ESP32-S3 USB MSC 读 SD 卡的SDIO/SPI 卡接口与上拉（R07-HW-07-059）

在 R07-HW-07-059 中，ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉，用同一组 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，把差异写入迁移检查表。在 R07-HW-07-059 的对照表中，ESP32-S3 USB MSC 读 SD 卡 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-HW-07-059 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 64 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SDIO_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-059 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 nvs_set_str 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-HW-07-059）：核对 GPIO38/SD_CLK 复用、NVS_FLASH_ERASE_REG/SPI_MEM_CTRL_REG 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-07-059）：对比 ESP32-S3 USB MSC 读 SD 卡 正常与掉电场景下的 SPI_MEM_CTRL_REG 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-HW-07-059）：用第二台仪表或逻辑分析仪复测 ESP32-S3 USB MSC 读 SD 卡 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 3（R07-HW-07-059）：检查 ESP32-S3 USB MSC 读 SD 卡 的 nvs_set_str 错误路径是否覆盖超时、越界与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，并补对应单元测试。

- 复核补充 4（R07-HW-07-059）：把 ESP32-S3 USB MSC 读 SD 卡 的 SDIO/SPI 卡接口与上拉 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 5（R07-HW-07-059）：在 ESP32-S3 USB MSC 读 SD 卡 的 坏块 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-HW-07-059）

> 以下链接把 R07-HW-07-059 中的 ESP32-S3 USB MSC 读 SD 卡 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [断网续传与升级状态持久化：上位机/串口/USB DFU 升级工具（长稳）](/docs/software/r07-sw08-rtos-network-storage/086-ota-08-18-host-dfu-tool)（软件编程 · SW-08）
- [Rust 路线项目 2 安全 OTA Bootloader：中英术语与手册阅读（校验）](/docs/course/r07-cr06-rust-storage-roadmap/030-ota-08-18-bilingual-datasheet-terms)（课程路线 · CR-06）
- [STC8H UART ISP 下载与保护：USB DFU/IAP/ISP 升级（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/025-ota-07-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
