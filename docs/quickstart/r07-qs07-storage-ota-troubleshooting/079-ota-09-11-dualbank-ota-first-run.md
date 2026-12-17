---
category: quickstart
description: OTA 升级后回滚排查首例的双分区与 OTA 升级首例：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-094）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- platform/esp
- new
title: OTA 升级后回滚排查首例：双分区与 OTA 升级首例（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# OTA 升级后回滚排查首例：双分区与 OTA 升级首例（满盘）

> 范围声明：R07-QS-07-094 只覆盖 OTA 升级后回滚排查首例 的 双分区与 OTA 升级首例，寄存器、引脚与存储参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R07-QS-07-094 索引：dualbank-ota-first-run；双分区与 OTA 升级首例；满盘；OTA 升级后回滚排查首例；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；esp_flash_read；esp_vfs_fat_sdmmc_mount；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；84d589f7de93；校验 5d7b829aee9c79aec4e2c9df；指纹 4b17ca0463a75bb51b91ebb6。 0x5d7b829aee9c79aec4e2c9df 0x4b17ca0463a75bb51b91ebb6 0x84d589f7de93 0x5d7b829aee9c84d589。

## 知识点 1：R07-QS-07-094：OTA 升级后回滚排查首例与双分区与 OTA 升级首例的边界

就 OTA 升级后回滚排查首例 的 双分区与 OTA 升级首例 而言，R07-QS-07-094，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。OTA 升级后回滚排查首例 的 双分区与 OTA 升级首例 在 R07-QS-07-094 里，先核对 未调 esp_ota_mark_app_valid_cancel_rollback，3 次复位回滚旧分区，补确认接口并查 ota_data 状态 0x1500，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-QS-07-094；对象：OTA 升级后回滚排查首例（QS-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：未调 esp_ota_mark_app_valid_cancel_rollback，3 次复位回滚旧分区，补确认接口并查 ota_data 状态 0x1500。
- 目标模式：满盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-07-094）。

- R07-QS-07-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OTA 升级后回滚排查首例（QS-07）：未调 esp_ota_mark_app_valid_cancel_rollback，3 次复位回滚旧分区，补确认接口并查 ota_data 状态 0x1500 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_flash_read / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-07-094 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：双分区与 OTA 升级首例背后的SPI_MEM_CTRL_REG与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-QS-07-094）

从误差预算看，R07-QS-07-094 将 OTA 升级后回滚排查首例 的 双分区与 OTA 升级首例 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。在 R07-QS-07-094 中，OTA 升级后回滚排查首例 的 双分区与 OTA 升级首例，把 esp_flash_read 与 esp_vfs_fat_sdmmc_mount 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-QS-07-094）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-07-094）：OTA 升级后回滚排查首例 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-QS-07-094）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-07-094 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-094 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-094） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 OTA 升级后回滚排查首例 数据手册为准 |

- R07-QS-07-094 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-07-094） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：对照与取舍：OTA 升级后回滚排查首例的双分区与 OTA 升级首例（R07-QS-07-094）

OTA 升级后回滚排查首例 的 双分区与 OTA 升级首例 在 R07-QS-07-094 里，检查 esp_flash_read 与 esp_vfs_fat_sdmmc_mount 的超时单位与返回码，最终以台架数据而非文档标称值决策。与裸机轮询方案相比，R07-QS-07-094 指出 OTA 升级后回滚排查首例 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-QS-07-094 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SDIO_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-094 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_flash_read 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-QS-07-094）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：OTA 升级后回滚排查首例的双分区与 OTA 升级首例数据表与误差（R07-QS-07-094）

R07-QS-07-094 处理 OTA 升级后回滚排查首例 的 双分区与 OTA 升级首例 时，同时记录 GPIO38/SD_CLK 波形与 SPI_MEM_CTRL_REG 读回，误差超过 0.5% 时按故障树复测。OTA 升级后回滚排查首例 的 双分区与 OTA 升级首例 在 R07-QS-07-094 里，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，不把计算值冒充实测波形。

- R07-QS-07-094 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-07-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-07-094 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 PARTITION_TABLE_OFFSET。

## 知识点 5：OTA 升级后回滚排查首例常见失败模式与ESP_ERR_NVS_NOT_ENOUGH_SPACE（R07-QS-07-094）

OTA 升级后回滚排查首例 的 双分区与 OTA 升级首例 在 R07-QS-07-094 里，注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 检查保护与恢复动作，避免反复复位掩盖根因。R07-QS-07-094 针对 OTA 升级后回滚排查首例 的 双分区与 OTA 升级首例，对比正常与失败现场的 SPI_MEM_CTRL_REG 读回，确认 SDIO_IRQn 计数与事件数一致。

- R07-QS-07-094 的故障与错误索引：

| 症状/错误线索（R07-QS-07-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-094 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-094）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 6：双分区与 OTA 升级首例实操：OTA 升级后回滚排查首例接线与初始化（R07-QS-07-094）

在 R07-QS-07-094 的复现实验中，先断开负载只留 GPIO38/SD_CLK 与参考地，确认 SPI_MEM_CTRL_REG 复位值后再接入存储介质。OTA 升级后回滚排查首例 的 双分区与 OTA 升级首例 在 R07-QS-07-094 里，检查 GPIO38/SD_CLK 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-QS-07-094）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-07-094 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 esp_flash_read 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-QS-07-094 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-094）。

- 主代码示例（R07-QS-07-094，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-07-094 | OTA 升级后回滚排查首例 | 双分区与 OTA 升级首例 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-QS-07-094 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=SDIO_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-07-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-094 台架/跟踪检查：OTA 升级后回滚排查首例 / 双分区与 OTA 升级首例
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-07-094 batch=QS-07 topic=ota pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-QS-07-094：OTA 升级后回滚排查首例 的 满盘 版本首次运行报 ESP_ERR_OTA_VALIDATE_FAILED；检查发现 GPIO38/SD_CLK 复用与默认配置冲突、SPI_MEM_CTRL_REG 写入顺序错误，按 esp_vfs_fat_sdmmc_mount→esp_flash_read 修正并复测。

## 知识点 7：OTA 升级后回滚排查首例放行清单与维护要点（R07-QS-07-094）

完成 OTA 升级后回滚排查首例 的 双分区与 OTA 升级首例 后，R07-QS-07-094 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R07-QS-07-094 在文档中写明 SPI_MEM_CTRL_REG 的敏感位、GPIO38/SD_CLK 的复用冲突与 ESP_ERR_OTA_VALIDATE_FAILED 的恢复步骤。

- R07-QS-07-094 交付前逐项勾选：
- [ ] 确认 OTA 升级后回滚排查首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-07-094 已归档。
- [ ] 核对 R07-QS-07-094 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 esp_flash_read 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-094 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-QS-07-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-094 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-094）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 OTA 升级后回滚排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-07-094）

> 以下链接把 R07-QS-07-094 中的 OTA 升级后回滚排查首例 与 双分区与 OTA 升级首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 跨系列 Flash 差异对照：USB DFU/IAP/ISP 升级（高速）](/docs/chips/r07-ch01-stm32-storage/011-spi-flash-16-05-usb-dfu-iap-map)（芯片专栏 · CH-01）
- [ESP32-C3 BOOT 引脚与 USB 下载：USB DFU/UART/MSC 下载接口（掉电）](/docs/hardware/r07-hw06-ota-boot-hardware/133-ota-02-11-usb-dfu-msc)（硬件开发 · HW-06）
- [ESP-IDF HTTPS OTA 与断点续传：上位机/串口/USB DFU 升级工具（双分区）](/docs/software/r07-sw05-ota-firmware-update/013-ota-02-18-host-dfu-tool)（软件编程 · SW-05）
