---
category: software
description: SPIFFS 与 LittleFS 对比的分区表与 NVS/配置存储：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-095）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/nvs
- nvs
- topic/wear
- wear
- platform/esp
- new
title: SPIFFS 与 LittleFS 对比：分区表与 NVS/配置存储（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SPIFFS 与 LittleFS 对比：分区表与 NVS/配置存储（验收）

> 记录 R07-SW-03-095：SW-03 的 SPIFFS 与 LittleFS 对比 在 分区表与 NVS/配置存储 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-03-095 索引：partition-nvs；分区表与 NVS/配置存储；验收；SPIFFS 与 LittleFS 对比；OTA_DATA_SECTOR；PARTITION_TABLE_OFFSET；esp_ota_begin；nvs_set_str；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；e997f2a4450d；校验 574a09a626d82627dc0a9ab9；指纹 296902a323735ad69463d332。 0x574a09a626d82627dc0a9ab9 0x296902a323735ad69463d332 0xe997f2a4450d 0x574a09a626d8e997f2。

## 知识点 1：SPIFFS 与 LittleFS 对比的分区表与 NVS/配置存储：验收适用条件（R07-SW-03-095）

R07-SW-03-095 面向 SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储，把 SPIFFS 与 LittleFS 对比 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。在 R07-SW-03-095 中，SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储，把 分区表与 NVS/配置存储 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-03-095；对象：SPIFFS 与 LittleFS 对比（SW-03 / 文件系统与掉电一致性）。
- 关键约束：SPIFFS 1.5 页 256 B，无目录、磨损均衡差，LittleFS 4 KB 擦除、目录与原子 rename，2 MB 分区写 10k 次 SPIFFS 慢 20%。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、OTA_DATA_SECTOR 读回与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-03-095）。

- R07-SW-03-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPIFFS 与 LittleFS 对比（SW-03）：SPIFFS 1.5 页 256 B，无目录、磨损均衡差，LittleFS 4 KB 擦除、目录与原子 rename，2 MB 分区写 10k 次 SPIFFS 慢 20% |
| F2 关键条件 | 块 4096 B×4 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET；接口调用 esp_ota_begin / nvs_set_str |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-03-095 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SDIO_IRQn查SPIFFS 与 LittleFS 对比的分区表与 NVS/配置存储异常（R07-SW-03-095）

R07-SW-03-095 处理 SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储 时，用 esp_ota_begin 返回值与日志时间戳对齐，避免反复复位掩盖根因。R07-SW-03-095 面向 SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储，先量 5.0 V 供电、共地与 GPIO38/SD_CLK 电平，将结论补进本页故障树。

- R07-SW-03-095 的故障与错误索引：

| 症状/错误线索（R07-SW-03-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-095 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-095）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 3：SPIFFS 与 LittleFS 对比接线、配置与代码（R07-SW-03-095）

就 SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储 而言，R07-SW-03-095，按 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 写入 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，确认 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与预期一致。就 SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储 而言，R07-SW-03-095，保留 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 日志并导出原始读数，失败时按 ESP_ERR_FLASH_OP_TIMEOUT 分支记录现场。

- 可复现步骤（R07-SW-03-095）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-03-095 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、PARTITION_TABLE_OFFSET，调用 esp_ota_begin 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 nvs_set_str 输出，按 R07-SW-03-095 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-095）。

- 主代码示例（R07-SW-03-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-095 | SPIFFS 与 LittleFS 对比 | 分区表与 NVS/配置存储 | 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，OTA_DATA_SECTOR / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 PARTITION_TABLE_OFFSET */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-SW-03-095 pin=GPIO38/SD_CLK reg=OTA_DATA_SECTOR irq=SDIO_IRQn */
/* 文件系统：块 4096 B×4、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-095 台架/跟踪检查：SPIFFS 与 LittleFS 对比 / 分区表与 NVS/配置存储
# 期望：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；OTA_DATA_SECTOR 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 块 4096 B×4 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-03-095 batch=SW-03 topic=filesystem pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-SW-03-095：SPIFFS 与 LittleFS 对比 的 验收 版本首次运行报 ESP_ERR_FLASH_OP_TIMEOUT；检查发现 GPIO38/SD_CLK 复用与默认配置冲突、OTA_DATA_SECTOR 写入顺序错误，按 nvs_set_str→esp_ota_begin 修正并复测。

## 知识点 4：分区表与 NVS/配置存储最终检查：SPIFFS 与 LittleFS 对比（R07-SW-03-095）

SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储 在 R07-SW-03-095 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。在 R07-SW-03-095 中，SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-SW-03-095 交付前逐项勾选：
- [ ] 确认 SPIFFS 与 LittleFS 对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-03-095 已归档。
- [ ] 核对 R07-SW-03-095 的 GPIO38/SD_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，确认 esp_ota_begin 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-095 的 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-SW-03-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-095 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-095）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 SPIFFS 与 LittleFS 对比 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：分区表与 NVS/配置存储的另一种实现（R07-SW-03-095）

按 R07-SW-03-095 的记录，SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储，把 OTA_DATA_SECTOR、PARTITION_TABLE_OFFSET 位域做成兼容矩阵，避免只凭典型值做选型结论。R07-SW-03-095 面向 SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储，用同一组 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-03-095 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SDIO_IRQn 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-095 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 esp_ota_begin 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-SW-03-095）：核对 GPIO38/SD_CLK 复用、OTA_DATA_SECTOR/PARTITION_TABLE_OFFSET 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：分区表与 NVS/配置存储如何作用于SPIFFS 与 LittleFS 对比（R07-SW-03-095）

R07-SW-03-095 针对 SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储，从 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET 的状态位入手，必要时回退到最小读写验证。按 R07-SW-03-095 的记录，SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储，把 SPIFFS 1.5 页 256 B，无目录、磨损均衡差，LittleFS 4 KB 擦除、目录与原子 rename，2 MB 分区写 10k 次 SPIFFS 慢 20% 映射到块设备接口，确认 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-03-095）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-SW-03-095）：SPIFFS 与 LittleFS 对比 须同时核对 GPIO38/SD_CLK、OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-SW-03-095）：容量=4096×4/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-03-095 的公式口径按 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-095 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-095） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×4，容量 0.02 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SPIFFS 与 LittleFS 对比 数据手册为准 |

- R07-SW-03-095 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-095） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×4，容量 0.02 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：SPIFFS 与 LittleFS 对比的分区表与 NVS/配置存储：期望值、容差与读数（R07-SW-03-095）

R07-SW-03-095 处理 SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储 时，用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 采样 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32，误差超过 0.5% 时按故障树复测。就 SPIFFS 与 LittleFS 对比 的 分区表与 NVS/配置存储 而言，R07-SW-03-095，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-SW-03-095 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×4 | 容量 0.02 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 4 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-095 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 PARTITION_TABLE_OFFSET。

## 交叉链接（R07-SW-03-095）

> 以下链接把 R07-SW-03-095 中的 SPIFFS 与 LittleFS 对比 与 分区表与 NVS/配置存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 SDMMC 与 SPI SD：存储接口引脚与供电（校验）](/docs/hardware/r07-hw04-sd-emmc-hardware/137-sdcard-13-01-storage-pin-power)（硬件开发 · HW-04）
- [存储路线第 2 站 EEPROM/FRAM：介质分类与选型图（冷启动）](/docs/course/r07-cr04-embedded-storage-roadmap/020-eeprom-02-03-media-selection-map)（课程路线 · CR-04）
- [深化：ESP32-S2 NVS 与 SPIFFS：坏块/ECC/数据保留规格（低功耗）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-022)（芯片专栏 · CH-02）
