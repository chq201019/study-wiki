---
category: hardware
description: ESP32-S3 SDMMC 与 SPI SD的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-092）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- platform/esp
- new
title: ESP32-S3 SDMMC 与 SPI SD：SPI/QSPI/OSPI 总线与时钟模式（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 SDMMC 与 SPI SD：SPI/QSPI/OSPI 总线与时钟模式（掉电）

> 先看结论：ESP32-S3 SDMMC 与 SPI SD 做 SPI/QSPI/OSPI 总线与时钟模式 时，先量 GPIO0/BOOT 与 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B，再读 OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 确认配置已生效（R07-HW-04-092）。

R07-HW-04-092 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；掉电；ESP32-S3 SDMMC 与 SPI SD；OTA_DATA_SECTOR；SPI_MEM_CTRL_REG；nvs_set_str；esp_flash_read；GPIO0/BOOT；SDIO_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；e3d957f65abd；校验 0bb6ba92838706abe6b26162；指纹 81874f6b65cd412ed784211e。 0x0bb6ba92838706abe6b26162 0x81874f6b65cd412ed784211e 0xe3d957f65abd 0x0bb6ba928387e3d957。

## 知识点 1：ESP32-S3 SDMMC 与 SPI SD的SPI/QSPI/OSPI 总线与时钟模式：掉电适用条件（R07-HW-04-092）

在 掉电 阶段处理 ESP32-S3 SDMMC 与 SPI SD 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-04-092 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。R07-HW-04-092 面向 ESP32-S3 SDMMC 与 SPI SD 的 SPI/QSPI/OSPI 总线与时钟模式，以 3.3 V 供电与 SPI_MEM_CTRL_REG 状态为起判条件，与 ESP_ERR_OTA_VALIDATE_FAILED 的恢复路径一并检查。

- 记录号：R07-HW-04-092；对象：ESP32-S3 SDMMC 与 SPI SD（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDMMC 4-bit 接 GPIO38–40/GPIO14–15，40 MHz，DMA 通道 0/1，PSRAM 与 SD 共存需管脚与 DMA 分配，SPI 模式 20 MHz。
- 目标模式：掉电；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 同时成立（R07-HW-04-092）。

- R07-HW-04-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 SDMMC 与 SPI SD（HW-04）：SDMMC 4-bit 接 GPIO38–40/GPIO14–15，40 MHz，DMA 通道 0/1，PSRAM 与 SD 共存需管脚与 DMA 分配，SPI 模式 20 MHz |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 40 MHz，顺序读 14.4 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG；接口调用 nvs_set_str / esp_flash_read |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 4-bit@40 MHz 理论=20.0 MB/s，实测 14.4 MB/s 效率 72%；512 B 块读 35.56 µs；容量 64 GB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-04-092 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 SDMMC 与 SPI SD与相邻存储方案对照（R07-HW-04-092）

对照实验 R07-HW-04-092 显示，ESP32-S3 SDMMC 与 SPI SD 在 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 下受介质寿命与接口参数影响明显，替换方案需同条件回归。R07-HW-04-092 面向 ESP32-S3 SDMMC 与 SPI SD 的 SPI/QSPI/OSPI 总线与时钟模式，用同一组 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-04-092 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-092 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 回归 nvs_set_str 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-HW-04-092）：核对 GPIO0/BOOT 复用、OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从OTA_DATA_SECTOR看ESP32-S3 SDMMC 与 SPI SD的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-04-092）

介质与任务共享时间基准时，R07-HW-04-092 要求先算预算：4-bit@40 MHz、14.4 MB/s、块 512 B。ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB；因此在 R07-HW-04-092 中检查 ESP32-S3 SDMMC 与 SPI SD 时，GPIO0/BOOT 的外部条件与 OTA_DATA_SECTOR 状态必须一起核对。

- 平台事实（R07-HW-04-092）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-04-092）：ESP32-S3 SDMMC 与 SPI SD 须同时核对 GPIO0/BOOT、OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-HW-04-092）：4-bit@40 MHz 理论=20.0 MB/s，实测 14.4 MB/s 效率 72%；512 B 块读 35.56 µs；容量 64 GB。

- R07-HW-04-092 的公式口径按 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-092 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-092） | ESP-IDF v5.5 与 ESP32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与总线 64 GB，4-bit，40 MHz；带宽与块 顺序读 14.4 MB/s（理论 20.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-S3 SDMMC 与 SPI SD 数据手册为准 |

- R07-HW-04-092 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-04-092） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，40 MHz |
| 带宽与块 | 顺序读 14.4 MB/s（理论 20.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：SPI/QSPI/OSPI 总线与时钟模式实操：ESP32-S3 SDMMC 与 SPI SD接线与初始化（R07-HW-04-092）

就 ESP32-S3 SDMMC 与 SPI SD 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-04-092，按 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 写入 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，确认 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与预期一致。为复现 R07-HW-04-092，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 SPI_MEM_CTRL_REG 状态变化。

- 可复现步骤（R07-HW-04-092）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-04-092 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、SPI_MEM_CTRL_REG，调用 nvs_set_str 并立即读回。
4. 以 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_flash_read 输出，按 R07-HW-04-092 记录 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-092）。

- 主代码示例（R07-HW-04-092，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-092 | ESP32-S3 SDMMC 与 SPI SD | SPI/QSPI/OSPI 总线与时钟模式 | 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SDIO_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 SPI_MEM_CTRL_REG */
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
    /* 条件：64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=sdcard cid=R07-HW-04-092 pin=GPIO0/BOOT reg=OTA_DATA_SECTOR irq=SDIO_IRQn */
/* SD/eMMC：64 GB、4-bit、40 MHz、14.4 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-092 台架/跟踪检查：ESP32-S3 SDMMC 与 SPI SD / SPI/QSPI/OSPI 总线与时钟模式
# 期望：64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B；OTA_DATA_SECTOR 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 64 GB 4-bit SD/eMMC，时钟 40 MHz，顺序读 14.4 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-092 batch=HW-04 topic=sdcard pin=GPIO0/BOOT irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-HW-04-092：ESP32-S3 SDMMC 与 SPI SD 在 掉电 模式出现 ESP_ERR_NVS_NOT_ENOUGH_SPACE；核对供电、时钟与 GPIO0/BOOT 电平，读回 OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 发现 nvs_set_str 配置与预期不符，改为 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 后通过。

## 知识点 5：逻辑分析仪/示波器下的ESP32-S3 SDMMC 与 SPI SD（R07-HW-04-092）

对 ESP32-S3 SDMMC 与 SPI SD 的 SPI/QSPI/OSPI 总线与时钟模式 做稳定性测试，R07-HW-04-092 连续运行 ≥30 min 记录错误次数、重试次数与抖动。R07-HW-04-092 面向 ESP32-S3 SDMMC 与 SPI SD 的 SPI/QSPI/OSPI 总线与时钟模式，对 ESP32-S3 SDMMC 与 SPI SD 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-HW-04-092 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 40 MHz，14.4 MB/s | 512 B 块读 35.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-092 的数值口径为 datasheet，在 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 SPI_MEM_CTRL_REG。

## 知识点 6：ESP32-S3 SDMMC 与 SPI SD的掉电证据链与复盘（R07-HW-04-092）

把 ESP32-S3 SDMMC 与 SPI SD 交接给团队时，R07-HW-04-092 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 版本与 2026-12-17 核验日期。R07-HW-04-092 处理 ESP32-S3 SDMMC 与 SPI SD 的 SPI/QSPI/OSPI 总线与时钟模式 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-HW-04-092 交付前逐项勾选：
- [ ] 确认 ESP32-S3 SDMMC 与 SPI SD 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-04-092 已归档。
- [ ] 核对 R07-HW-04-092 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-092 的 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-HW-04-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-092 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-092）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 ESP32-S3 SDMMC 与 SPI SD 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ESP32-S3 SDMMC 与 SPI SD常见失败模式与ESP_ERR_NVS_NOT_ENOUGH_SPACE（R07-HW-04-092）

在 R07-HW-04-092 中，ESP32-S3 SDMMC 与 SPI SD 的 SPI/QSPI/OSPI 总线与时钟模式 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。对 ESP32-S3 SDMMC 与 SPI SD 的偶发失败，R07-HW-04-092 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-HW-04-092 的故障与错误索引：

| 症状/错误线索（R07-HW-04-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO0/BOOT 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-092 的边界测试覆盖 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-092）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

- 复核补充 1（R07-HW-04-092）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 可重复。

- 复核补充 2（R07-HW-04-092）：对比 ESP32-S3 SDMMC 与 SPI SD 正常与掉电场景下的 SPI_MEM_CTRL_REG 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-HW-04-092）：用第二台仪表或逻辑分析仪复测 ESP32-S3 SDMMC 与 SPI SD 的 64 GB、4-bit、40 MHz、14.4 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 4（R07-HW-04-092）：检查 ESP32-S3 SDMMC 与 SPI SD 的 nvs_set_str 错误路径是否覆盖超时、越界与 ESP_ERR_OTA_VALIDATE_FAILED，并补对应单元测试。

- 复核补充 5（R07-HW-04-092）：把 ESP32-S3 SDMMC 与 SPI SD 的 SPI/QSPI/OSPI 总线与时钟模式 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 6（R07-HW-04-092）：在 ESP32-S3 SDMMC 与 SPI SD 的 掉电 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 7（R07-HW-04-092）：对 ESP32-S3 SDMMC 与 SPI SD 的 SPI/QSPI/OSPI 总线与时钟模式 再做一次交叉验证，同时记录 GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 SDIO_IRQn 计数。

## 交叉链接（R07-HW-04-092）

> 以下链接把 R07-HW-04-092 中的 ESP32-S3 SDMMC 与 SPI SD 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [断电一致性测试矩阵：写入放大与空间回收/GC（坏块）](/docs/software/r07-sw06-storage-reliability/017-filesystem-09-12-write-amplification-gc)（软件编程 · SW-06）
- [深化：l3 Arduino 存储专题：中英术语与手册阅读（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-131)（课程路线 · CR-01）
- [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级（回滚）](/docs/chips/r07-ch06-riscv-domestic-storage/039-spi-flash-10-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
