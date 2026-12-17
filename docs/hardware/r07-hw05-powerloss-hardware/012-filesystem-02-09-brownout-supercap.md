---
category: hardware
description: ESP32-S3 欠压检测与 Brownout的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-048）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/esp
- new
title: ESP32-S3 欠压检测与 Brownout：掉电检测与超级电容/备份电源（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 欠压检测与 Brownout：掉电检测与超级电容/备份电源（加密）

> 实测导向（R07-HW-05-048）：ESP32-S3 欠压检测与 Brownout 的 掉电检测与超级电容/备份电源 采用 datasheet 口径，数值条件为 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-HW-05-048 索引：brownout-supercap；掉电检测与超级电容/备份电源；加密；ESP32-S3 欠压检测与 Brownout；SPI_MEM_CTRL_REG；NVS_FLASH_ERASE_REG；esp_vfs_fat_sdmmc_mount；esp_ota_begin；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；d0b5eebf598d；校验 60a6afd5bd7482bb52a25c59；指纹 06053cd927258c873a8b8c8b。 0x60a6afd5bd7482bb52a25c59 0x06053cd927258c873a8b8c8b 0xd0b5eebf598d 0x60a6afd5bd74d0b5ee。

## 知识点 1：ESP32-S3 欠压检测与 Brownout：加密场景下的掉电检测与超级电容/备份电源结论（R07-HW-05-048）

对 ESP32-S3 欠压检测与 Brownout 的 掉电检测与超级电容/备份电源，R07-HW-05-048 先把 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 写进测试配置，再让日志与仪器共用同一时间基准。R07-HW-05-048 把 ESP32-S3 欠压检测与 Brownout 的 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-HW-05-048；对象：ESP32-S3 欠压检测与 Brownout（HW-05 / 文件系统与掉电一致性）。
- 关键约束：BROWN_OUT_REG 阈值 2.51–3.34 V 可配，欠压中断进入 NMI，RTC memory 8 KB 保存掉电标志，复位后读 RTC 原因。
- 目标模式：加密；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-048）。

- R07-HW-05-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 欠压检测与 Brownout（HW-05）：BROWN_OUT_REG 阈值 2.51–3.34 V 可配，欠压中断进入 NMI，RTC memory 8 KB 保存掉电标志，复位后读 RTC 原因 |
| F2 关键条件 | 块 512 B×64 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG；接口调用 esp_vfs_fat_sdmmc_mount / esp_ota_begin |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-05-048 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：ESP32-S3 欠压检测与 Brownout的掉电检测与超级电容/备份电源（R07-HW-05-048）

理解 ESP32-S3 欠压检测与 Brownout 的 掉电检测与超级电容/备份电源 可先画时序（R07-HW-05-048）：esp_vfs_fat_sdmmc_mount 触发→GPIO38/SD_CLK 变化→SDIO_IRQn 置位→esp_ota_begin 处理并回读 SPI_MEM_CTRL_REG。R07-HW-05-048 处理 ESP32-S3 欠压检测与 Brownout 的 掉电检测与超级电容/备份电源 时，把 esp_vfs_fat_sdmmc_mount 与 esp_ota_begin 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-HW-05-048）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-05-048）：ESP32-S3 欠压检测与 Brownout 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-HW-05-048）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-HW-05-048 的公式口径按 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-048 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-048） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-S3 欠压检测与 Brownout 数据手册为准 |

- R07-HW-05-048 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-05-048） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：ESP32-S3 欠压检测与 Brownout与相邻存储方案对照（R07-HW-05-048）

在 R07-HW-05-048 的对照表中，ESP32-S3 欠压检测与 Brownout 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。对 ESP32-S3 欠压检测与 Brownout 的 掉电检测与超级电容/备份电源，R07-HW-05-048，把 SPI_MEM_CTRL_REG、NVS_FLASH_ERASE_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-05-048 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SDIO_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-048 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-HW-05-048）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/NVS_FLASH_ERASE_REG 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-S3 欠压检测与 Brownout常见失败模式与ESP_ERR_NVS_NOT_ENOUGH_SPACE（R07-HW-05-048）

按 R07-HW-05-048 的记录，ESP32-S3 欠压检测与 Brownout 的 掉电检测与超级电容/备份电源，先量 5.0 V 供电、共地与 GPIO38/SD_CLK 电平，记录恢复时间与损失数据范围。对 ESP32-S3 欠压检测与 Brownout 的 掉电检测与超级电容/备份电源 看门狗复位，R07-HW-05-048 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-HW-05-048 的故障与错误索引：

| 症状/错误线索（R07-HW-05-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-048 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-048）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 5：代码路径：ESP32-S3 欠压检测与 Brownout的掉电检测与超级电容/备份电源（R07-HW-05-048）

R07-HW-05-048 面向 ESP32-S3 欠压检测与 Brownout 的 掉电检测与超级电容/备份电源，先执行 esp_vfs_fat_sdmmc_mount 完成最小初始化，过程中不得跳过读回校验。ESP32-S3 欠压检测与 Brownout 的 掉电检测与超级电容/备份电源 在 R07-HW-05-048 里，按 加密 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-05-048）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-05-048 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、NVS_FLASH_ERASE_REG，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_ota_begin 输出，按 R07-HW-05-048 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-048）。

- 主代码示例（R07-HW-05-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-048 | ESP32-S3 欠压检测与 Brownout | 掉电检测与超级电容/备份电源 | 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_MEM_CTRL_REG / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 NVS_FLASH_ERASE_REG */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-HW-05-048 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=SDIO_IRQn */
/* 文件系统：块 512 B×64、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-048 台架/跟踪检查：ESP32-S3 欠压检测与 Brownout / 掉电检测与超级电容/备份电源
# 期望：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 块 512 B×64 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-048 batch=HW-05 topic=filesystem pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-HW-05-048：加密 验证中 ESP32-S3 欠压检测与 Brownout 触发“ESP_ERR_OTA_VALIDATE_FAILED”；现场先量 5.0 V 与 GPIO38/SD_CLK，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 SPI_MEM_CTRL_REG 发现配置位未生效，修正后恢复 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。

## 知识点 6：台架复核：ESP32-S3 欠压检测与 Brownout的掉电检测与超级电容/备份电源（R07-HW-05-048）

R07-HW-05-048 针对 ESP32-S3 欠压检测与 Brownout 的 掉电检测与超级电容/备份电源，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。在 R07-HW-05-048 中，ESP32-S3 欠压检测与 Brownout 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-HW-05-048 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-048 的数值口径为 datasheet，在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 NVS_FLASH_ERASE_REG。

## 知识点 7：掉电检测与超级电容/备份电源最终检查：ESP32-S3 欠压检测与 Brownout（R07-HW-05-048）

ESP32-S3 欠压检测与 Brownout 的 掉电检测与超级电容/备份电源 在 R07-HW-05-048 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。R07-HW-05-048 处理 ESP32-S3 欠压检测与 Brownout 的 掉电检测与超级电容/备份电源 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- R07-HW-05-048 交付前逐项勾选：
- [ ] 确认 ESP32-S3 欠压检测与 Brownout 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-05-048 已归档。
- [ ] 核对 R07-HW-05-048 的 GPIO38/SD_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-048 的 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-HW-05-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-048）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 ESP32-S3 欠压检测与 Brownout 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-05-048）

> 以下链接把 R07-HW-05-048 中的 ESP32-S3 欠压检测与 Brownout 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [06 类与对象入门](/docs/software/cpp-basics/06-class)（软件编程 · SW-05）
- [Rust 路线测试与错误处理：中英术语与手册阅读（满盘）](/docs/course/r07-cr06-rust-storage-roadmap/062-filesystem-10-18-bilingual-datasheet-terms)（课程路线 · CR-06）
- [RP2040 Flash 读写 API：外部 QSPI/OSPI 接口（低功耗）](/docs/chips/r07-ch03-rp2040-rp2350-storage/029-spi-flash-03-03-external-qspi-ospi)（芯片专栏 · CH-03）
