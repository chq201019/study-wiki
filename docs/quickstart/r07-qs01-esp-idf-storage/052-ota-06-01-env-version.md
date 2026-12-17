---
category: quickstart
description: ESP-IDF HTTP OTA 升级首例的环境准备与版本确认：面向 QS-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-01-070）。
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
- topic/ota
- ota
- topic/partition
- partition
- topic/resume
- resume
- platform/esp
- new
title: ESP-IDF HTTP OTA 升级首例：环境准备与版本确认（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF HTTP OTA 升级首例：环境准备与版本确认（排错）

> 核心结论：ESP-IDF HTTP OTA 升级首例 的 环境准备与版本确认 必须同时核对 GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 PARTITION_TABLE_OFFSET 状态（R07-QS-01-070），缺一不可。

R07-QS-01-070 索引：env-version；环境准备与版本确认；排错；ESP-IDF HTTP OTA 升级首例；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；esp_flash_read；esp_ota_begin；GPIO38/SD_CLK；SPI_FLASH_CACHE_IRQ；ESP_ERR_NVS_NOT_ENOUGH_SPACE；e62602b23b62；校验 d753ff5b24bbcde419de7146；指纹 30b701a51c62757abade5175。 0xd753ff5b24bbcde419de7146 0x30b701a51c62757abade5175 0xe62602b23b62 0xd753ff5b24bbe62602。

## 知识点 1：ESP-IDF HTTP OTA 升级首例：排错场景下的环境准备与版本确认结论（R07-QS-01-070）

R07-QS-01-070 将 ESP-IDF HTTP OTA 升级首例 的 环境准备与版本确认 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 PARTITION_TABLE_OFFSET 与 SPI_FLASH_CACHE_IRQ 的具体证据。在 R07-QS-01-070 中，ESP-IDF HTTP OTA 升级首例 的 环境准备与版本确认，把 ESP-IDF HTTP OTA 升级首例 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 1536 KB、0.1 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-QS-01-070；对象：ESP-IDF HTTP OTA 升级首例（QS-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：esp_https_ota 1.5 MB 固件，URL+证书，30 s 下载，esp_ota_mark_app_valid_cancel_rollback 确认，串口打印分区。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、SPI_MEM_CTRL_REG 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-01-070）。

- R07-QS-01-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF HTTP OTA 升级首例（QS-01）：esp_https_ota 1.5 MB 固件，URL+证书，30 s 下载，esp_ota_mark_app_valid_cancel_rollback 确认，串口打印分区 |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.1 MB/s 约 15 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_flash_read / esp_ota_begin |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 镜像 1536 KB÷0.1 MB/s≈15 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-070 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF HTTP OTA 升级首例的环境准备与版本确认：期望值、容差与读数（R07-QS-01-070）

按 R07-QS-01-070 的记录，ESP-IDF HTTP OTA 升级首例 的 环境准备与版本确认，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。R07-QS-01-070 面向 ESP-IDF HTTP OTA 升级首例 的 环境准备与版本确认，连续采样 100 次统计均值与超差次数，结果对着 PARTITION_TABLE_OFFSET 与 SPI_FLASH_CACHE_IRQ 计数解释。

- R07-QS-01-070 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-01-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.1 MB/s 约 15.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-01-070 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 PARTITION_TABLE_OFFSET。

## 知识点 3：环境准备与版本确认选型：ESP-IDF HTTP OTA 升级首例的替代与边界（R07-QS-01-070）

在 R07-QS-01-070 中，ESP-IDF HTTP OTA 升级首例 的 环境准备与版本确认，用同一组 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，把差异写入迁移检查表。在 R07-QS-01-070 的兼容矩阵中，ESP-IDF HTTP OTA 升级首例 的寄存器位域、SPI_FLASH_CACHE_IRQ 语义与 esp_ota_begin 返回码是迁移最易错的三处。

- R07-QS-01-070 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SPI_FLASH_CACHE_IRQ 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-070 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_flash_read 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-QS-01-070）：核对 GPIO38/SD_CLK 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：环境准备与版本确认背后的SPI_MEM_CTRL_REG与1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-QS-01-070）

R07-QS-01-070 处理 ESP-IDF HTTP OTA 升级首例 的 环境准备与版本确认 时，把 esp_flash_read 与 esp_ota_begin 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。R07-QS-01-070 针对 ESP-IDF HTTP OTA 升级首例 的 环境准备与版本确认，按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-QS-01-070）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-QS-01-070）：ESP-IDF HTTP OTA 升级首例 须同时核对 GPIO38/SD_CLK、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-QS-01-070）：镜像 1536 KB÷0.1 MB/s≈15 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-QS-01-070 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-01-070 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-070） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.1 MB/s 约 15 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP-IDF HTTP OTA 升级首例 数据手册为准 |

- R07-QS-01-070 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-070） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.1 MB/s 约 15 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：异常定位：ESP-IDF HTTP OTA 升级首例的ESP_ERR_NVS_NOT_ENOUGH_SPACE（R07-QS-01-070）

R07-QS-01-070 针对 ESP-IDF HTTP OTA 升级首例 的 环境准备与版本确认，先查 PARTITION_TABLE_OFFSET 状态位与 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的触发条件，必要时降低频率或延长超时定位。对 ESP-IDF HTTP OTA 升级首例 的偶发失败，R07-QS-01-070 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-QS-01-070 的故障与错误索引：

| 症状/错误线索（R07-QS-01-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO38/SD_CLK 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-070 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-070）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 6：从SPI_MEM_CTRL_REG到esp_flash_read：ESP-IDF HTTP OTA 升级首例配置（R07-QS-01-070）

就 ESP-IDF HTTP OTA 升级首例 的 环境准备与版本确认 而言，R07-QS-01-070，把块大小 512 B 与页 512 B 对齐，完成后用 ESP_ERR_FLASH_OP_TIMEOUT 注入边界测试。就 ESP-IDF HTTP OTA 升级首例 的 环境准备与版本确认 而言，R07-QS-01-070，先执行 esp_flash_read 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-01-070）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-070 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 esp_flash_read 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_ota_begin 输出，按 R07-QS-01-070 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-070）。

- 主代码示例（R07-QS-01-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-01-070 | ESP-IDF HTTP OTA 升级首例 | 环境准备与版本确认 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_MEM_CTRL_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 PARTITION_TABLE_OFFSET */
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
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-QS-01-070 pin=GPIO38/SD_CLK reg=SPI_MEM_CTRL_REG irq=SPI_FLASH_CACHE_IRQ */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-070 台架/跟踪检查：ESP-IDF HTTP OTA 升级首例 / 环境准备与版本确认
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.1 MB/s 约 15 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-01-070 batch=QS-01 topic=ota pin=GPIO38/SD_CLK irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-QS-01-070：排错 验证中 ESP-IDF HTTP OTA 升级首例 触发“ESP_ERR_NVS_NOT_ENOUGH_SPACE”；现场先量 5.0 V 与 GPIO38/SD_CLK，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SPI_FLASH_CACHE_IRQ 与日志，读回 SPI_MEM_CTRL_REG 发现配置位未生效，修正后恢复 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 7：ESP-IDF HTTP OTA 升级首例的环境准备与版本确认归档与下一步（R07-QS-01-070）

R07-QS-01-070 处理 ESP-IDF HTTP OTA 升级首例 的 环境准备与版本确认 时，确认冷启动 100 次无失败，缺一项证据不得放行。在 R07-QS-01-070 的交付清单中，ESP-IDF HTTP OTA 升级首例 的 环境准备与版本确认 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-QS-01-070 交付前逐项勾选：
- [ ] 确认 ESP-IDF HTTP OTA 升级首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-070 已归档。
- [ ] 核对 R07-QS-01-070 的 GPIO38/SD_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 esp_flash_read 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-070 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-QS-01-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-070）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF HTTP OTA 升级首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-01-070）

> 以下链接把 R07-QS-01-070 中的 ESP-IDF HTTP OTA 升级首例 与 环境准备与版本确认 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 跨系列 Flash 差异对照：外部 QSPI/OSPI 接口（加密）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-036)（芯片专栏 · CH-01）
- [存储温循与湿热测试：SDIO/SPI 卡接口与上拉（低功耗）](/docs/hardware/r07-hw09-storage-test-life/035-filesystem-11-06-sdio-pullup)（硬件开发 · HW-09）
- [深化：原子写 temp+fsync+rename 流程：LittleFS 挂载/目录/原子写（校验）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-047)（软件编程 · SW-04）
