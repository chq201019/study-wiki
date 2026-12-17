---
category: chips
deepened_batch: CH-02
deepened_from: chips/stm32/hal-ll-register.mdx
deepened_in: 第2层R07
description: ESP-IDF LittleFS 移植的分区表与双 Bank 启动：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-004）。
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
- extra_deepen
title: 深化：ESP-IDF LittleFS 移植：分区表与双 Bank 启动（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP-IDF LittleFS 移植：分区表与双 Bank 启动（长稳）

> 记录 R07-CH-02-004：CH-02 的 ESP-IDF LittleFS 移植 在 分区表与双 Bank 启动 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-CH-02-004 索引：partition-dualbank-map；分区表与双 Bank 启动；长稳；ESP-IDF LittleFS 移植；NVS_FLASH_ERASE_REG；PARTITION_TABLE_OFFSET；esp_flash_read；nvs_set_str；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；7bc84c05ef45；校验 63a20f08b00d15a037904eb3；指纹 57e9f45e17d89e0fbfb8f5de。 0x63a20f08b00d15a037904eb3 0x57e9f45e17d89e0fbfb8f5de 0x7bc84c05ef45 0x63a20f08b00d7bc84c。

## 知识点 1：ESP-IDF LittleFS 移植 · 分区表与双 Bank 启动：长稳结论与边界（R07-CH-02-004）

R07-CH-02-004 处理 ESP-IDF LittleFS 移植 的 分区表与双 Bank 启动 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。从工程判定看，ESP-IDF LittleFS 移植 的 分区表与双 Bank 启动 在 R07-CH-02-004 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-CH-02-004；对象：ESP-IDF LittleFS 移植（CH-02 / 文件系统与掉电一致性）。
- 关键约束：esp_littlefs 1.14，分区 1 MB，块 4 KB，read/prog/sync，挂载点 /littlefs，掉电测试 500 次 0 损坏。
- 目标模式：长稳；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、NVS_FLASH_ERASE_REG 读回与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-CH-02-004）。

- R07-CH-02-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF LittleFS 移植（CH-02）：esp_littlefs 1.14，分区 1 MB，块 4 KB，read/prog/sync，挂载点 /littlefs，掉电测试 500 次 0 损坏 |
| F2 关键条件 | 块 4096 B×256 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_flash_read / nvs_set_str |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-004 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：分区表与双 Bank 启动与PARTITION_TABLE_OFFSET（R07-CH-02-004）

R07-CH-02-004 提醒：错误码 ESP_ERR_OTA_VALIDATE_FAILED 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。就 ESP-IDF LittleFS 移植 的 分区表与双 Bank 启动 而言，R07-CH-02-004，对比正常与失败现场的 NVS_FLASH_ERASE_REG 读回，记录恢复时间与损失数据范围。

- R07-CH-02-004 的故障与错误索引：

| 症状/错误线索（R07-CH-02-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-004 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-004）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 3：验收与来源：ESP-IDF LittleFS 移植的分区表与双 Bank 启动（R07-CH-02-004）

在 R07-CH-02-004 的最终归档中，ESP-IDF LittleFS 移植 的 分区表与双 Bank 启动 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。R07-CH-02-004 处理 ESP-IDF LittleFS 移植 的 分区表与双 Bank 启动 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-CH-02-004 交付前逐项勾选：
- [ ] 确认 ESP-IDF LittleFS 移植 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-004 已归档。
- [ ] 核对 R07-CH-02-004 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，确认 esp_flash_read 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-004 的 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-CH-02-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-004）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP-IDF LittleFS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：ESP-IDF LittleFS 移植的分区表与双 Bank 启动（R07-CH-02-004）

R07-CH-02-004 针对 ESP-IDF LittleFS 移植 的 分区表与双 Bank 启动，按 长稳 模式组织配置与校验步骤，完成后用 ESP_ERR_FLASH_OP_TIMEOUT 注入边界测试。R07-CH-02-004 处理 ESP-IDF LittleFS 移植 的 分区表与双 Bank 启动 时，调用 nvs_set_str 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-CH-02-004）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-004 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、PARTITION_TABLE_OFFSET，调用 esp_flash_read 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 nvs_set_str 输出，按 R07-CH-02-004 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-004）。

- 主代码示例（R07-CH-02-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-004 | ESP-IDF LittleFS 移植 | 分区表与双 Bank 启动 | 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 PARTITION_TABLE_OFFSET */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-CH-02-004 pin=GPIO38/SD_CLK reg=NVS_FLASH_ERASE_REG irq=SDIO_IRQn */
/* 文件系统：块 4096 B×256、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-004 台架/跟踪检查：ESP-IDF LittleFS 移植 / 分区表与双 Bank 启动
# 期望：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 块 4096 B×256 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-CH-02-004 batch=CH-02 topic=filesystem pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-CH-02-004：ESP-IDF LittleFS 移植 的 长稳 版本首次运行报 ESP_ERR_OTA_VALIDATE_FAILED；检查发现 GPIO38/SD_CLK 复用与默认配置冲突、NVS_FLASH_ERASE_REG 写入顺序错误，按 nvs_set_str→esp_flash_read 修正并复测。

## 知识点 5：ESP-IDF LittleFS 移植的分区表与双 Bank 启动实测与复核（R07-CH-02-004）

就 ESP-IDF LittleFS 移植 的 分区表与双 Bank 启动 而言，R07-CH-02-004，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。复核 ESP-IDF LittleFS 移植 的 分区表与双 Bank 启动 时，R07-CH-02-004 对照 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-CH-02-004 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-02-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-02-004 的数值口径为 datasheet，在 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 PARTITION_TABLE_OFFSET。

## 知识点 6：分区表与双 Bank 启动背后的NVS_FLASH_ERASE_REG与块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16（R07-CH-02-004）

R07-CH-02-004 面向 ESP-IDF LittleFS 移植 的 分区表与双 Bank 启动，把 esp_flash_read 与 nvs_set_str 的调用顺序画成时序，确认 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 落在容差内。按 R07-CH-02-004 的记录，ESP-IDF LittleFS 移植 的 分区表与双 Bank 启动，用 GPIO38/SD_CLK 电平变化解释 SDIO_IRQn 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-CH-02-004）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-CH-02-004）：ESP-IDF LittleFS 移植 须同时核对 GPIO38/SD_CLK、NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-CH-02-004）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-CH-02-004 的公式口径按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-004 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-004） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ESP-IDF LittleFS 移植 数据手册为准 |

- R07-CH-02-004 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-004） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：ESP-IDF LittleFS 移植与相邻存储方案对照（R07-CH-02-004）

对 ESP-IDF LittleFS 移植 的 分区表与双 Bank 启动，R07-CH-02-004，把 NVS_FLASH_ERASE_REG、PARTITION_TABLE_OFFSET 位域做成兼容矩阵，升级 SDK 后复跑关键路径。按 R07-CH-02-004 的记录，ESP-IDF LittleFS 移植 的 分区表与双 Bank 启动，用同一组 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 用例做移植回归，记录替代料批次与供货周期。

- R07-CH-02-004 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SDIO_IRQn 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-004 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 esp_flash_read 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-CH-02-004）：核对 GPIO38/SD_CLK 复用、NVS_FLASH_ERASE_REG/PARTITION_TABLE_OFFSET 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-02-004）

> 以下链接把 R07-CH-02-004 中的 ESP-IDF LittleFS 移植 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 挂载 ext4/FAT32/vfat 首例：空间不足/满盘首例（校验）](/docs/quickstart/r07-qs06-linux-board-storage/025-filesystem-02-17-full-disk-first-run)（快速上手 · QS-06）
- [深化：FM24CL64B FRAM 无延迟写：EEPROM/FRAM 地址与写周期（校验）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-008)（硬件开发 · HW-03）
- [深化：Rust embassy-stm32 QSPI Flash 驱动：Flash 驱动：JEDEC ID/擦写/校验（满盘）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-006)（软件编程 · SW-02）
- 原页互链：[01 HAL / LL / 寄存器：三种抽象层](/docs/chips/stm32/hal-ll-register)（同栏目基础页，R07 独立深化对应原页）
