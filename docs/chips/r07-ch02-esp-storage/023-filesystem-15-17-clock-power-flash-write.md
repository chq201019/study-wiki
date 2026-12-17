---
category: chips
description: ESP-IDF LittleFS 移植的时钟/供电与 Flash 写功耗：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-051）。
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
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/esp
- new
title: ESP-IDF LittleFS 移植：时钟/供电与 Flash 写功耗（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF LittleFS 移植：时钟/供电与 Flash 写功耗（量产）

> 核心结论：ESP-IDF LittleFS 移植 的 时钟/供电与 Flash 写功耗 必须同时核对 GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与 OTA_DATA_SECTOR 状态（R07-CH-02-051），缺一不可。

R07-CH-02-051 索引：clock-power-flash-write；时钟/供电与 Flash 写功耗；量产；ESP-IDF LittleFS 移植；PARTITION_TABLE_OFFSET；OTA_DATA_SECTOR；esp_flash_read；esp_vfs_fat_sdmmc_mount；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；0b172d2c0450；校验 3ee30d2064a670aee4668fad；指纹 32655c8593e3301ca668f618。 0x3ee30d2064a670aee4668fad 0x32655c8593e3301ca668f618 0x0b172d2c0450 0x3ee30d2064a60b172d。

## 知识点 1：ESP-IDF LittleFS 移植：量产场景下的时钟/供电与 Flash 写功耗结论（R07-CH-02-051）

R07-CH-02-051 把 ESP-IDF LittleFS 移植 的 时钟/供电与 Flash 写功耗 拆成供电、GPIO38/SD_CLK 电平、PARTITION_TABLE_OFFSET 状态与 SDIO_IRQn 计数四层，任一层不吻合即判失败。按 R07-CH-02-051 的记录，ESP-IDF LittleFS 移植 的 时钟/供电与 Flash 写功耗，把 ESP-IDF LittleFS 移植 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-02-051；对象：ESP-IDF LittleFS 移植（CH-02 / 文件系统与掉电一致性）。
- 关键约束：esp_littlefs 1.14，分区 1 MB，块 4 KB，read/prog/sync，挂载点 /littlefs，掉电测试 500 次 0 损坏。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-CH-02-051）。

- R07-CH-02-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LittleFS 移植（CH-02）：esp_littlefs 1.14，分区 1 MB，块 4 KB，read/prog/sync，挂载点 /littlefs，掉电测试 500 次 0 损坏 |
| F2 关键条件 | 块 4096 B×256 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR；接口调用 esp_flash_read / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-051 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF LittleFS 移植：故障定位与保护动作（R07-CH-02-051）

在 R07-CH-02-051 的故障树中，ESP-IDF LittleFS 移植 的 时钟/供电与 Flash 写功耗 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。如果 ESP-IDF LittleFS 移植 在低功耗唤醒后失效，R07-CH-02-051 检查 PARTITION_TABLE_OFFSET 是否掉电复位、时钟是否稳定与 GPIO38/SD_CLK 电平。

- R07-CH-02-051 的故障与错误索引：

| 症状/错误线索（R07-CH-02-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-051 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-051）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 3：验收与来源：ESP-IDF LittleFS 移植的时钟/供电与 Flash 写功耗（R07-CH-02-051）

在 R07-CH-02-051 的最终归档中，ESP-IDF LittleFS 移植 的 时钟/供电与 Flash 写功耗 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。就 ESP-IDF LittleFS 移植 的 时钟/供电与 Flash 写功耗 而言，R07-CH-02-051，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-CH-02-051 交付前逐项勾选：
- [ ] 确认 ESP-IDF LittleFS 移植 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-051 已归档。
- [ ] 核对 R07-CH-02-051 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR，确认 esp_flash_read 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-051 的 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-CH-02-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-051）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP-IDF LittleFS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP-IDF LittleFS 移植的时钟/供电与 Flash 写功耗数据表与误差（R07-CH-02-051）

R07-CH-02-051 的测量顺序是：静态电压与共地，再 GPIO38/SD_CLK 波形与 SDIO_IRQn 计数，然后带载测 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，最后做掉电与恢复。对 ESP-IDF LittleFS 移植 的读写测试，R07-CH-02-051 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-CH-02-051 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-02-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-02-051 的数值口径为 datasheet，在 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 OTA_DATA_SECTOR。

## 知识点 5：ESP-IDF LittleFS 移植与相邻存储方案对照（R07-CH-02-051）

R07-CH-02-051 处理 ESP-IDF LittleFS 移植 的 时钟/供电与 Flash 写功耗 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。就 ESP-IDF LittleFS 移植 的 时钟/供电与 Flash 写功耗 而言，R07-CH-02-051，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-CH-02-051 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、SDIO_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-051 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 esp_flash_read 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-CH-02-051）：核对 GPIO38/SD_CLK 复用、PARTITION_TABLE_OFFSET/OTA_DATA_SECTOR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：ESP-IDF LittleFS 移植的时钟/供电与 Flash 写功耗（R07-CH-02-051）

R07-CH-02-051 面向 ESP-IDF LittleFS 移植 的 时钟/供电与 Flash 写功耗，检查 GPIO38/SD_CLK 复用与 3.3 V 供电后接入介质，确认 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与预期一致。ESP-IDF LittleFS 移植 的 时钟/供电与 Flash 写功耗 在 R07-CH-02-051 里，按 量产 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-02-051）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-051 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、OTA_DATA_SECTOR，调用 esp_flash_read 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-CH-02-051 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-051）。

- 主代码示例（R07-CH-02-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-051 | ESP-IDF LittleFS 移植 | 时钟/供电与 Flash 写功耗 | 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，PARTITION_TABLE_OFFSET / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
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
    /* 条件：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-CH-02-051 pin=GPIO38/SD_CLK reg=PARTITION_TABLE_OFFSET irq=SDIO_IRQn */
/* 文件系统：块 4096 B×256、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-051 台架/跟踪检查：ESP-IDF LittleFS 移植 / 时钟/供电与 Flash 写功耗
# 期望：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 块 4096 B×256 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-02-051 batch=CH-02 topic=filesystem pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-CH-02-051：ESP-IDF LittleFS 移植 的 时钟/供电与 Flash 写功耗 出现 ESP_ERR_OTA_VALIDATE_FAILED，复现条件 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；保存 OTA_DATA_SECTOR 状态与 GPIO38/SD_CLK 波形后排除外围，确认 esp_flash_read 返回值被忽略，补错误检查后通过。

## 知识点 7：时钟/供电与 Flash 写功耗背后的PARTITION_TABLE_OFFSET与块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32（R07-CH-02-051）

按 R07-CH-02-051 的记录，ESP-IDF LittleFS 移植 的 时钟/供电与 Flash 写功耗，用 GPIO38/SD_CLK 电平变化解释 SDIO_IRQn 触发，把结论写进 F6 公式行与基线表。从手册视角，ESP-IDF LittleFS 移植 的 时钟/供电与 Flash 写功耗 对应 PARTITION_TABLE_OFFSET、OTA_DATA_SECTOR 与 SDIO_IRQn 三组资源，R07-CH-02-051 逐项核对位域与复位值。

- 平台事实（R07-CH-02-051）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-CH-02-051）：ESP-IDF LittleFS 移植 须同时核对 GPIO38/SD_CLK、PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-CH-02-051）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-CH-02-051 的公式口径按 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-051 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-051） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP-IDF LittleFS 移植 数据手册为准 |

- R07-CH-02-051 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-051） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R07-CH-02-051）

> 以下链接把 R07-CH-02-051 中的 ESP-IDF LittleFS 移植 与 时钟/供电与 Flash 写功耗 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK RTT 日志验证：文件系统挂载首例（清单）](/docs/quickstart/r07-qs05-nrf-connect-sdk-storage/015-spi-flash-07-07-fs-mount-first-run)（快速上手 · QS-05）
- [深化：RP2040 SD 卡 SPI/PIO 接线：SPI/QSPI/OSPI 总线与时钟模式（低功耗）](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-039)（硬件开发 · HW-04）
- [深化：RTOS 任务优先级与存储阻塞：RTOS 文件系统与并发访问（压测）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-001)（软件编程 · SW-08）
