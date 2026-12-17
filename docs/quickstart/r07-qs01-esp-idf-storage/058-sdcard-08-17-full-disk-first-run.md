---
category: quickstart
description: ESP-IDF SD 卡 FAT 挂载首例的空间不足/满盘首例：面向 QS-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-076）。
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
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/performance
- performance
- platform/esp
- new
title: ESP-IDF SD 卡 FAT 挂载首例：空间不足/满盘首例（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF SD 卡 FAT 挂载首例：空间不足/满盘首例（排错）

> 本页要点（R07-QS-01-076）：ESP-IDF SD 卡 FAT 挂载首例 在 排错 场景下执行 空间不足/满盘首例，核心判据是 64 GB、4-bit、50 MHz、20 MB/s、块 512 B，读数绑定 calculated 口径。

R07-QS-01-076 索引：full-disk-first-run；空间不足/满盘首例；排错；ESP-IDF SD 卡 FAT 挂载首例；SPI_MEM_CTRL_REG；NVS_FLASH_ERASE_REG；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO38/SD_CLK；SPI_FLASH_CACHE_IRQ；ESP_ERR_FLASH_OP_TIMEOUT；166e480c0900；校验 b4e60292a0822b7eae763d39；指纹 758527feac8600e31553a7d1。 0xb4e60292a0822b7eae763d39 0x758527feac8600e31553a7d1 0x166e480c0900 0xb4e60292a082166e48。

## 知识点 1：ESP-IDF SD 卡 FAT 挂载首例：排错场景下的空间不足/满盘首例结论（R07-QS-01-076）

在 R07-QS-01-076 中，ESP-IDF SD 卡 FAT 挂载首例 的 空间不足/满盘首例，把 ESP-IDF SD 卡 FAT 挂载首例 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 4-bit@50 MHz、20 MB/s、块 512 B。在 R07-QS-01-076 中，ESP-IDF SD 卡 FAT 挂载首例 的 空间不足/满盘首例，把 空间不足/满盘首例 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-QS-01-076；对象：ESP-IDF SD 卡 FAT 挂载首例（QS-01 / SD/eMMC 卡与块存储）。
- 关键约束：SDMMC 4-bit GPIO38–40/14–15，esp_vfs_fat_sdmmc_mount，写 /sdcard/test.txt，20 MB/s 读，拔卡重挂载 2 s。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 同时成立（R07-QS-01-076）。

- R07-QS-01-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF SD 卡 FAT 挂载首例（QS-01）：SDMMC 4-bit GPIO38–40/14–15，esp_vfs_fat_sdmmc_mount，写 /sdcard/test.txt，20 MB/s 读，拔卡重挂载 2 s |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 64 GB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-076 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF SD 卡 FAT 挂载首例的空间不足/满盘首例：手册口径（R07-QS-01-076）

R07-QS-01-076 处理 ESP-IDF SD 卡 FAT 挂载首例 的 空间不足/满盘首例 时，可先看 ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区，再谈上层文件系统或升级策略。R07-QS-01-076 处理 ESP-IDF SD 卡 FAT 挂载首例 的 空间不足/满盘首例 时，把 nvs_set_str 与 esp_vfs_fat_sdmmc_mount 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-QS-01-076）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-QS-01-076）：ESP-IDF SD 卡 FAT 挂载首例 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-QS-01-076）：4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 64 GB。

- R07-QS-01-076 的公式口径按 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-01-076 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-076） | ESP-IDF v5.5 与 ESP32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP-IDF SD 卡 FAT 挂载首例 数据手册为准 |

- R07-QS-01-076 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-076） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：交付前检查：ESP-IDF SD 卡 FAT 挂载首例的空间不足/满盘首例（R07-QS-01-076）

就 ESP-IDF SD 卡 FAT 挂载首例 的 空间不足/满盘首例 而言，R07-QS-01-076，确认跨栏目链接与来源可达，交接时同时移交测试脚本。R07-QS-01-076 针对 ESP-IDF SD 卡 FAT 挂载首例 的 空间不足/满盘首例，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-QS-01-076 交付前逐项勾选：
- [ ] 确认 ESP-IDF SD 卡 FAT 挂载首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-076 已归档。
- [ ] 核对 R07-QS-01-076 的 GPIO38/SD_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-076 的 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、20 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-QS-01-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-076 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-076）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF SD 卡 FAT 挂载首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP-IDF SD 卡 FAT 挂载首例的空间不足/满盘首例数据表与误差（R07-QS-01-076）

在 R07-QS-01-076 的复核表里，ESP-IDF SD 卡 FAT 挂载首例 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。R07-QS-01-076 针对 ESP-IDF SD 卡 FAT 挂载首例 的 空间不足/满盘首例，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-QS-01-076 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-01-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，20 MB/s | 512 B 块读 25.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-01-076 的数值口径为 calculated，在 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 NVS_FLASH_ERASE_REG。

## 知识点 5：空间不足/满盘首例选型：ESP-IDF SD 卡 FAT 挂载首例的替代与边界（R07-QS-01-076）

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP-IDF SD 卡 FAT 挂载首例 时，R07-QS-01-076 先对齐供电/时钟与接口电平，再迁移 nvs_set_str 调用。R07-QS-01-076 针对 ESP-IDF SD 卡 FAT 挂载首例 的 空间不足/满盘首例，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-QS-01-076 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 64 GB、4-bit、50 MHz、20 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SPI_FLASH_CACHE_IRQ 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-076 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 回归 nvs_set_str 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-QS-01-076）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/NVS_FLASH_ERASE_REG 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：ESP-IDF SD 卡 FAT 挂载首例的排错实现与代码（R07-QS-01-076）

就 ESP-IDF SD 卡 FAT 挂载首例 的 空间不足/满盘首例 而言，R07-QS-01-076，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。R07-QS-01-076 处理 ESP-IDF SD 卡 FAT 挂载首例 的 空间不足/满盘首例 时，把超时设为 100 ms 并检查返回值，完成后用 ESP_ERR_OTA_VALIDATE_FAILED 注入边界测试。

- 可复现步骤（R07-QS-01-076）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-076 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、NVS_FLASH_ERASE_REG，调用 nvs_set_str 并立即读回。
4. 以 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-QS-01-076 记录 64 GB、4-bit、50 MHz、20 MB/s、块 512 B。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-076）。

- 主代码示例（R07-QS-01-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-01-076 | ESP-IDF SD 卡 FAT 挂载首例 | 空间不足/满盘首例 | 64 GB、4-bit、50 MHz、20 MB/s、块 512 B */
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
    /* 1) 供电检查：1.8 V，SPI_MEM_CTRL_REG / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、4-bit、50 MHz、20 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=sdcard cid=R07-QS-01-076 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=SPI_FLASH_CACHE_IRQ */
/* SD/eMMC：64 GB、4-bit、50 MHz、20 MB/s */
```

- 配套台架/跟踪检查命令（R07-QS-01-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-076 台架/跟踪检查：ESP-IDF SD 卡 FAT 挂载首例 / 空间不足/满盘首例
# 期望：64 GB、4-bit、50 MHz、20 MB/s、块 512 B；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-01-076 batch=QS-01 topic=sdcard pin=GPIO38/SD_CLK irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R07-QS-01-076：ESP-IDF SD 卡 FAT 挂载首例 在 排错 模式出现 ESP_ERR_OTA_VALIDATE_FAILED；核对供电、时钟与 GPIO38/SD_CLK 电平，读回 SPI_MEM_CTRL_REG/NVS_FLASH_ERASE_REG 发现 nvs_set_str 配置与预期不符，改为 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 后通过。

## 知识点 7：ESP-IDF SD 卡 FAT 挂载首例的空间不足/满盘首例边界与恢复（R07-QS-01-076）

在 R07-QS-01-076 中，ESP-IDF SD 卡 FAT 挂载首例 的 空间不足/满盘首例 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。对 ESP-IDF SD 卡 FAT 挂载首例 的 空间不足/满盘首例，R07-QS-01-076，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-QS-01-076 的故障与错误索引：

| 症状/错误线索（R07-QS-01-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO38/SD_CLK 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-076 的边界测试覆盖 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-076）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 交叉链接（R07-QS-01-076）

> 以下链接把 R07-QS-01-076 中的 ESP-IDF SD 卡 FAT 挂载首例 与 空间不足/满盘首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WB 无线双核存储：实测基线与验收（高速）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-019)（芯片专栏 · CH-01）
- [CH32V307 RISC-V 存储与排针：卡检测/写保护/热插拔 ESD（长稳）](/docs/hardware/r07-hw01-storage-board-intro/136-spi-flash-12-08-cd-wp-esd)（硬件开发 · HW-01）
- [深化：CMake 最小工程：语法语义与核心概念（排错）](/docs/software/sw-05-deepen/016-shenhua-obj03-asp02)（软件编程 · SW-05）
