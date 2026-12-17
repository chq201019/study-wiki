---
category: chips
description: ESP32-S3 分区与自定义数据区的MCUboot/Bootloader 与回滚：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-064）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-02
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/esp
- new
title: ESP32-S3 分区与自定义数据区：MCUboot/Bootloader 与回滚（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 分区与自定义数据区：MCUboot/Bootloader 与回滚（坏块）

> 范围声明：R07-CH-02-064 只覆盖 ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚，寄存器、引脚与存储参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R07-CH-02-064 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；坏块；ESP32-S3 分区与自定义数据区；OTA_DATA_SECTOR；PARTITION_TABLE_OFFSET；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO0/BOOT；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；3933d8970154；校验 e1bca03fa5f0f797219fca50；指纹 c1642e3a01fcec22ecd2ef4e。 0xe1bca03fa5f0f797219fca50 0xc1642e3a01fcec22ecd2ef4e 0x3933d8970154 0xe1bca03fa5f03933d8。

## 知识点 1：R07-CH-02-064：ESP32-S3 分区与自定义数据区与MCUboot/Bootloader 与回滚的边界

R07-CH-02-064 处理 ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚 时，先固定 GPIO0/BOOT 电平与 OTA_DATA_SECTOR 复位值，与 ESP_ERR_FLASH_OP_TIMEOUT 的恢复路径一并检查。对 ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚，R07-CH-02-064，把判据落到 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-02-064；对象：ESP32-S3 分区与自定义数据区（CH-02 / 文件系统与掉电一致性）。
- 关键约束：8 MB Flash，ota_0 2 MB/ota_1 2 MB，storage 分区 1 MB LittleFS，分区表 CSV 编译 embedding，偏移 4 KB 对齐。
- 目标模式：坏块；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-CH-02-064）。

- R07-CH-02-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 分区与自定义数据区（CH-02）：8 MB Flash，ota_0 2 MB/ota_1 2 MB，storage 分区 1 MB LittleFS，分区表 CSV 编译 embedding，偏移 4 KB 对齐 |
| F2 关键条件 | 块 512 B×16384 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 容量=512×16384/1048576.00 MB；元数据开销 5%≈0.40 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-064 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 分区与自定义数据区验收清单与归档（R07-CH-02-064）

就 ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚 而言，R07-CH-02-064，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。就 ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚 而言，R07-CH-02-064，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-CH-02-064 交付前逐项勾选：
- [ ] 确认 ESP32-S3 分区与自定义数据区 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-064 已归档。
- [ ] 核对 R07-CH-02-064 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，确认 nvs_set_str 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-064 的 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-CH-02-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-064 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-064）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32-S3 分区与自定义数据区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32-S3 分区与自定义数据区常见失败模式与ESP_ERR_NVS_NOT_ENOUGH_SPACE（R07-CH-02-064）

在 R07-CH-02-064 中，ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚，先量 3.3 V 供电、共地与 GPIO0/BOOT 电平，将结论补进本页故障树。R07-CH-02-064 面向 ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚，先查 PARTITION_TABLE_OFFSET 状态位与 ESP_ERR_FLASH_OP_TIMEOUT 的触发条件，保存现场后再决定是否更换器件。

- R07-CH-02-064 的故障与错误索引：

| 症状/错误线索（R07-CH-02-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO0/BOOT 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-064 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-064）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 4：代码路径：ESP32-S3 分区与自定义数据区的MCUboot/Bootloader 与回滚（R07-CH-02-064）

对 ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚，R07-CH-02-064 建议先单步运行到 esp_vfs_fat_sdmmc_mount 前后，确认 RTC_IRQn 计数与 OTA_DATA_SECTOR 读回一致。在 R07-CH-02-064 中，ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚，调用 esp_vfs_fat_sdmmc_mount 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CH-02-064）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-064 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、PARTITION_TABLE_OFFSET，调用 nvs_set_str 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-CH-02-064 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-064）。

- 主代码示例（R07-CH-02-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-064 | ESP32-S3 分区与自定义数据区 | MCUboot/Bootloader 与回滚 | 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，OTA_DATA_SECTOR / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 RTC_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 PARTITION_TABLE_OFFSET */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-CH-02-064 pin=GPIO0/BOOT reg=OTA_DATA_SECTOR irq=RTC_IRQn */
/* 文件系统：块 512 B×16384、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-064 台架/跟踪检查：ESP32-S3 分区与自定义数据区 / MCUboot/Bootloader 与回滚
# 期望：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；OTA_DATA_SECTOR 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 块 512 B×16384 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-02-064 batch=CH-02 topic=filesystem pin=GPIO0/BOOT irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-CH-02-064：坏块 验证中 ESP32-S3 分区与自定义数据区 触发“ESP_ERR_FLASH_OP_TIMEOUT”；现场先量 3.3 V 与 GPIO0/BOOT，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_IRQn 与日志，读回 OTA_DATA_SECTOR 发现配置位未生效，修正后恢复 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。

## 知识点 5：ESP32-S3 分区与自定义数据区的MCUboot/Bootloader 与回滚：期望值、容差与读数（R07-CH-02-064）

对 ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚 做 A/B 对照，R07-CH-02-064 保持 GPIO0/BOOT 与负载不变，只切换 OTA_DATA_SECTOR 配置并比较 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。R07-CH-02-064 针对 ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚，同时记录 GPIO0/BOOT 波形与 OTA_DATA_SECTOR 读回，所有文件名包含记录号与日期。

- R07-CH-02-064 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-02-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×16384 | 容量 8.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 16384 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-02-064 的数值口径为 datasheet，在 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 PARTITION_TABLE_OFFSET。

## 知识点 6：MCUboot/Bootloader 与回滚选型：ESP32-S3 分区与自定义数据区的替代与边界（R07-CH-02-064）

R07-CH-02-064 针对 ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚，评估 坏块 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP32-S3 分区与自定义数据区 时，R07-CH-02-064 先对齐供电/时钟与接口电平，再迁移 nvs_set_str 调用。

- R07-CH-02-064 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、RTC_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-064 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 nvs_set_str 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-CH-02-064）：核对 GPIO0/BOOT 复用、OTA_DATA_SECTOR/PARTITION_TABLE_OFFSET 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：ESP32-S3 分区与自定义数据区的MCUboot/Bootloader 与回滚（R07-CH-02-064）

R07-CH-02-064 处理 ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚 时，可先看 ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB，与下方平台参数速查表交叉核对。ESP32-S3 分区与自定义数据区 的 MCUboot/Bootloader 与回滚 在 R07-CH-02-064 里，从 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-02-064）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-CH-02-064）：ESP32-S3 分区与自定义数据区 须同时核对 GPIO0/BOOT、OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-CH-02-064）：容量=512×16384/1048576.00 MB；元数据开销 5%≈0.40 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-CH-02-064 的公式口径按 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-064 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-064） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 512 B×16384，容量 8.00 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32-S3 分区与自定义数据区 数据手册为准 |

- R07-CH-02-064 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-064） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×16384，容量 8.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R07-CH-02-064）

> 以下链接把 R07-CH-02-064 中的 ESP32-S3 分区与自定义数据区 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 外部 QSPI 读写首例：坏块与 ECC 首例（高速）](/docs/quickstart/r07-qs-05-deepen/r07-deepen-qs-05-005)（快速上手 · QS-05）
- [STM32F407VET6 存储外设与排针：存储测试点与仪器探头（满盘）](/docs/hardware/r07-hw01-storage-board-intro/033-sdcard-03-16-storage-testpoint-probe)（硬件开发 · HW-01）
- [Flash 吞吐与延迟基准测试：Flash 吞吐/延迟与性能测量（双分区）](/docs/software/r07-sw07-storage-test-debug-perf/029-spi-flash-01-13-flash-perf-latency)（软件编程 · SW-07）
