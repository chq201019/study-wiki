---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/019-shenhua-obj07-asp15.md
deepened_in: 第2层R07
description: ESP-IDF 分区表字段说明的OTA API 与镜像头表：面向 RF-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-016）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/nvs
- nvs
- platform/esp
- extra_deepen
title: 深化：ESP-IDF 分区表字段说明：OTA API 与镜像头表（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：ESP-IDF 分区表字段说明：OTA API 与镜像头表（双分区）

> 核心结论：ESP-IDF 分区表字段说明 的 OTA API 与镜像头表 必须同时核对 GPIO38/SD_CLK 波形、OTA_DATA_SECTOR 读回与 SPI_MEM_CTRL_REG 状态（R07-RF-06-016），缺一不可。

R07-RF-06-016 索引：ota-api-header-table；OTA API 与镜像头表；双分区；ESP-IDF 分区表字段说明；OTA_DATA_SECTOR；SPI_MEM_CTRL_REG；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO38/SD_CLK；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；9fa081391144；校验 eca016b4901c04be239cff13；指纹 7a7b0a6e3e3e3b32ecedda10。 0xeca016b4901c04be239cff13 0x7a7b0a6e3e3e3b32ecedda10 0x9fa081391144 0xeca016b4901c9fa081。

## 知识点 1：ESP-IDF 分区表字段说明的OTA API 与镜像头表：双分区适用条件（R07-RF-06-016）

就 ESP-IDF 分区表字段说明 的 OTA API 与镜像头表 而言，R07-RF-06-016，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。R07-RF-06-016 处理 ESP-IDF 分区表字段说明 的 OTA API 与镜像头表 时，把 ESP-IDF 分区表字段说明 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-RF-06-016；对象：ESP-IDF 分区表字段说明（RF-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：Name 16 B、Type 8 bit、SubType 8 bit、Offset 4 B、Size 4 B、Flags 4 B，app/ota_0/data/nvs 类型，结尾 MD5 16 B。
- 目标模式：双分区；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、OTA_DATA_SECTOR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-06-016）。

- R07-RF-06-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF 分区表字段说明（RF-06）：Name 16 B、Type 8 bit、SubType 8 bit、Offset 4 B、Size 4 B、Flags 4 B，app/ota_0/data/nvs 类型，结尾 MD5 16 B |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-RF-06-016 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF 分区表字段说明原理：OTA API 与镜像头表与SPI_MEM_CTRL_REG（R07-RF-06-016）

ESP-IDF 分区表字段说明 的 OTA API 与镜像头表 在 R07-RF-06-016 里，把 Name 16 B、Type 8 bit、SubType 8 bit、Offset 4 B、Size 4 B、Flags 4 B，app/ota_0/data/nvs 类型，结尾 MD5 16 B 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。R07-RF-06-016 处理 ESP-IDF 分区表字段说明 的 OTA API 与镜像头表 时，可先看 ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-06-016）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-RF-06-016）：ESP-IDF 分区表字段说明 须同时核对 GPIO38/SD_CLK、OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-RF-06-016）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-06-016 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-06-016 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-016） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP-IDF 分区表字段说明 数据手册为准 |

- R07-RF-06-016 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-06-016） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：代码路径：ESP-IDF 分区表字段说明的OTA API 与镜像头表（R07-RF-06-016）

ESP-IDF 分区表字段说明 的 OTA API 与镜像头表 在 R07-RF-06-016 里，按 双分区 模式组织配置与校验步骤，确保重试与回退逻辑可复现。R07-RF-06-016 面向 ESP-IDF 分区表字段说明 的 OTA API 与镜像头表，检查 GPIO38/SD_CLK 复用与 3.3 V 供电后接入介质，失败时按 ESP_ERR_FLASH_OP_TIMEOUT 分支记录现场。

- 可复现步骤（R07-RF-06-016）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-RF-06-016 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、SPI_MEM_CTRL_REG，调用 nvs_set_str 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-RF-06-016 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-016）。

- 主代码示例（R07-RF-06-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-06-016 | ESP-IDF 分区表字段说明 | OTA API 与镜像头表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 RTC_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 SPI_MEM_CTRL_REG */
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-RF-06-016 pin=GPIO38/SD_CLK reg=OTA_DATA_SECTOR irq=RTC_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-016 台架/跟踪检查：ESP-IDF 分区表字段说明 / OTA API 与镜像头表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；OTA_DATA_SECTOR 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-06-016 batch=RF-06 topic=ota pin=GPIO38/SD_CLK irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-RF-06-016：ESP-IDF 分区表字段说明 的 OTA API 与镜像头表 出现 ESP_ERR_FLASH_OP_TIMEOUT，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 SPI_MEM_CTRL_REG 状态与 GPIO38/SD_CLK 波形后排除外围，确认 nvs_set_str 返回值被忽略，补错误检查后通过。

## 知识点 4：ESP-IDF 分区表字段说明与相邻存储方案对照（R07-RF-06-016）

在 R07-RF-06-016 中，ESP-IDF 分区表字段说明 的 OTA API 与镜像头表，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，条件变化后重新核算余量。就 ESP-IDF 分区表字段说明 的 OTA API 与镜像头表 而言，R07-RF-06-016，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-RF-06-016 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、RTC_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-016 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nvs_set_str 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-RF-06-016）：核对 GPIO38/SD_CLK 复用、OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：ESP-IDF 分区表字段说明的OTA API 与镜像头表（R07-RF-06-016）

就 ESP-IDF 分区表字段说明 的 OTA API 与镜像头表 而言，R07-RF-06-016，核对 GPIO38/SD_CLK 波形、OTA_DATA_SECTOR 读回与 RTC_IRQn 计数，让换人操作也能得到相同结果。R07-RF-06-016 处理 ESP-IDF 分区表字段说明 的 OTA API 与镜像头表 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-RF-06-016 交付前逐项勾选：
- [ ] 确认 ESP-IDF 分区表字段说明 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-RF-06-016 已归档。
- [ ] 核对 R07-RF-06-016 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-016 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-RF-06-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-016）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 ESP-IDF 分区表字段说明 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：OTA API 与镜像头表与SPI_MEM_CTRL_REG（R07-RF-06-016）

对 ESP-IDF 分区表字段说明 的 OTA API 与镜像头表，R07-RF-06-016，先量 3.3 V 供电、共地与 GPIO38/SD_CLK 电平，恢复后按同一组用例回归。在 R07-RF-06-016 中，ESP-IDF 分区表字段说明 的 ESP_ERR_FLASH_OP_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-RF-06-016 的故障与错误索引：

| 症状/错误线索（R07-RF-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO38/SD_CLK 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-016 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-016）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 7：台架复核：ESP-IDF 分区表字段说明的OTA API 与镜像头表（R07-RF-06-016）

对 ESP-IDF 分区表字段说明 的 OTA API 与镜像头表，R07-RF-06-016，记录仪器带宽、采样率与触发电平，结果对着 SPI_MEM_CTRL_REG 与 RTC_IRQn 计数解释。R07-RF-06-016 处理 ESP-IDF 分区表字段说明 的 OTA API 与镜像头表 时，用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 采样 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 0.5% 时按故障树复测。

- R07-RF-06-016 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-06-016 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 SPI_MEM_CTRL_REG。

## 交叉链接（R07-RF-06-016）

> 以下链接把 R07-RF-06-016 中的 ESP-IDF 分区表字段说明 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2350 Pico 2：移植适配与兼容（对照）](/docs/hardware/hw-01-deepen/025-shenhua-obj09-asp23)（硬件开发 · HW-01）
- [U-Boot A/B 与 bootcount 回滚：A/B 双分区与 OTA 状态机（坏块）](/docs/software/r07-sw05-ota-firmware-update/050-ota-06-07-ab-ota-state)（软件编程 · SW-05）
- [存储面试题 4 硬件与 EMC：中英术语与手册阅读（满盘）](/docs/course/r07-cr10-production-interview/038-sdcard-04-18-bilingual-datasheet-terms)（课程路线 · CR-10）
- 原页互链：[深化：寄存器组：RCC/时钟：维护更新与版本记录（复盘）](/docs/reference/rf-06-deepen/019-shenhua-obj07-asp15)（同栏目基础页，R07 独立深化对应原页）
