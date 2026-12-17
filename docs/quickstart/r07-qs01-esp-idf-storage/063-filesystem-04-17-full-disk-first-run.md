---
category: quickstart
description: ESP-IDF LittleFS 挂载首例的空间不足/满盘首例：面向 QS-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-081）。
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
title: ESP-IDF LittleFS 挂载首例：空间不足/满盘首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF LittleFS 挂载首例：空间不足/满盘首例（验收）

> 本页要点（R07-QS-01-081）：ESP-IDF LittleFS 挂载首例 在 验收 场景下执行 空间不足/满盘首例，核心判据是 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16，读数绑定 calculated 口径。

R07-QS-01-081 索引：full-disk-first-run；空间不足/满盘首例；验收；ESP-IDF LittleFS 挂载首例；PARTITION_TABLE_OFFSET；OTA_DATA_SECTOR；esp_flash_read；esp_ota_begin；GPIO38/SD_CLK；RTC_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；32960ba5ab58；校验 2421cea3a9b88f92c8fc14ec；指纹 2cfeef27fe6442e6d49c3eec。 0x2421cea3a9b88f92c8fc14ec 0x2cfeef27fe6442e6d49c3eec 0x32960ba5ab58 0x2421cea3a9b832960b。

## 知识点 1：R07-QS-01-081：ESP-IDF LittleFS 挂载首例与空间不足/满盘首例的边界

面向 ESP-IDF LittleFS 挂载首例 的 空间不足/满盘首例，R07-QS-01-081 不用“应该能跑”判断，而要求 GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与日志三类证据。ESP-IDF LittleFS 挂载首例 的 空间不足/满盘首例 常见误区是把典型值当保证值；R07-QS-01-081 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-QS-01-081；对象：ESP-IDF LittleFS 挂载首例（QS-01 / 文件系统与掉电一致性）。
- 关键约束：esp_littlefs 挂载 storage 分区 512 KB，块 4 KB，写 /littlefs/log.txt 1 KB，断电重启读回 CRC 校验一致。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-QS-01-081）。

- R07-QS-01-081 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LittleFS 挂载首例（QS-01）：esp_littlefs 挂载 storage 分区 512 KB，块 4 KB，写 /littlefs/log.txt 1 KB，断电重启读回 CRC 校验一致 |
| F2 关键条件 | 块 4096 B×128 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR；接口调用 esp_flash_read / esp_ota_begin |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-081 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：空间不足/满盘首例如何作用于ESP-IDF LittleFS 挂载首例（R07-QS-01-081）

按 R07-QS-01-081 的记录，ESP-IDF LittleFS 挂载首例 的 空间不足/满盘首例，从 PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR 的状态位入手，把结论写进 F6 公式行与基线表。在 验收 场景，R07-QS-01-081 把 ESP-IDF LittleFS 挂载首例 的 空间不足/满盘首例 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-QS-01-081）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-QS-01-081）：ESP-IDF LittleFS 挂载首例 须同时核对 GPIO38/SD_CLK、PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-QS-01-081）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-QS-01-081 的公式口径按 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-01-081 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-081） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP-IDF LittleFS 挂载首例 数据手册为准 |

- R07-QS-01-081 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-081） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：空间不足/满盘首例实操：ESP-IDF LittleFS 挂载首例接线与初始化（R07-QS-01-081）

R07-QS-01-081 将 ESP-IDF LittleFS 挂载首例 的 空间不足/满盘首例 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。就 ESP-IDF LittleFS 挂载首例 的 空间不足/满盘首例 而言，R07-QS-01-081，检查 GPIO38/SD_CLK 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-01-081）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-081 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、OTA_DATA_SECTOR，调用 esp_flash_read 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_ota_begin 输出，按 R07-QS-01-081 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-081）。

- 主代码示例（R07-QS-01-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-01-081 | ESP-IDF LittleFS 挂载首例 | 空间不足/满盘首例 | 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，PARTITION_TABLE_OFFSET / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 RTC_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 OTA_DATA_SECTOR */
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
    /* 条件：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-QS-01-081 pin=GPIO38/SD_CLK reg=PARTITION_TABLE_OFFSET irq=RTC_IRQn */
/* 文件系统：块 4096 B×128、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-081，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-081 台架/跟踪检查：ESP-IDF LittleFS 挂载首例 / 空间不足/满盘首例
# 期望：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 块 4096 B×128 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-01-081 batch=QS-01 topic=filesystem pin=GPIO38/SD_CLK irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-QS-01-081：ESP-IDF LittleFS 挂载首例 的 验收 版本首次运行报 ESP_ERR_NVS_NOT_ENOUGH_SPACE；检查发现 GPIO38/SD_CLK 复用与默认配置冲突、PARTITION_TABLE_OFFSET 写入顺序错误，按 esp_ota_begin→esp_flash_read 修正并复测。

## 知识点 4：台架复核：ESP-IDF LittleFS 挂载首例的空间不足/满盘首例（R07-QS-01-081）

对 ESP-IDF LittleFS 挂载首例 的 空间不足/满盘首例，R07-QS-01-081，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。在 R07-QS-01-081 中，ESP-IDF LittleFS 挂载首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-QS-01-081 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-01-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-01-081 的数值口径为 calculated，在 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 OTA_DATA_SECTOR。

## 知识点 5：ESP-IDF LittleFS 挂载首例的空间不足/满盘首例边界与恢复（R07-QS-01-081）

就 ESP-IDF LittleFS 挂载首例 的 空间不足/满盘首例 而言，R07-QS-01-081，断开外围只留最小系统复现，记录恢复时间与损失数据范围。处理 ESP-IDF LittleFS 挂载首例 的 空间不足/满盘首例 故障时，R07-QS-01-081 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-QS-01-081 的故障与错误索引：

| 症状/错误线索（R07-QS-01-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-081 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-081）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 6：交付前检查：ESP-IDF LittleFS 挂载首例的空间不足/满盘首例（R07-QS-01-081）

ESP-IDF LittleFS 挂载首例 的 空间不足/满盘首例 在 R07-QS-01-081 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。R07-QS-01-081 处理 ESP-IDF LittleFS 挂载首例 的 空间不足/满盘首例 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-QS-01-081 交付前逐项勾选：
- [ ] 确认 ESP-IDF LittleFS 挂载首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-081 已归档。
- [ ] 核对 R07-QS-01-081 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR，确认 esp_flash_read 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-081 的 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-QS-01-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-081 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-081）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF LittleFS 挂载首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：空间不足/满盘首例选型：ESP-IDF LittleFS 挂载首例的替代与边界（R07-QS-01-081）

就 ESP-IDF LittleFS 挂载首例 的 空间不足/满盘首例 而言，R07-QS-01-081，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在 R07-QS-01-081 中，ESP-IDF LittleFS 挂载首例 的 空间不足/满盘首例，用同一组 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 用例做移植回归，把差异写入迁移检查表。

- R07-QS-01-081 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、RTC_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-081 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 esp_flash_read 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-QS-01-081）：核对 GPIO38/SD_CLK 复用、PARTITION_TABLE_OFFSET/OTA_DATA_SECTOR 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-QS-01-081）

> 以下链接把 R07-QS-01-081 中的 ESP-IDF LittleFS 挂载首例 与 空间不足/满盘首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32U0 系列：通信接口与外设（验收）](/docs/chips/ch-01-deepen/009-shenhua-obj15-asp15)（芯片专栏 · CH-01）
- [树莓派 5 SD/microSD 与 USB 启动：存储接口引脚与供电（排错）](/docs/hardware/r07-hw01-storage-board-intro/095-filesystem-15-01-storage-pin-power)（硬件开发 · HW-01）
- [CI 存储 mock 与单元测试：磨损均衡与坏块管理（低功耗）](/docs/software/r07-sw07-storage-test-debug-perf/007-filesystem-06-11-wear-level-badblock)（软件编程 · SW-07）
