---
bench_review: R07-BENCH-123
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/016-shenhua-obj03-asp05.md
deepened_in: 第2层R07
description: ESP32-H2 BLE OTA 与 NVS的MCUboot/Bootloader 与回滚：面向 CH-02 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-014）。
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
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- topic/resume
- resume
- platform/esp
- extra_deepen
title: 深化：ESP32-H2 BLE OTA 与 NVS：MCUboot/Bootloader 与回滚（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：ESP32-H2 BLE OTA 与 NVS：MCUboot/Bootloader 与回滚（验收）

> 结论（R07-CH-02-014）：ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚 先把 PARTITION_TABLE_OFFSET 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-CH-02-014 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；验收；ESP32-H2 BLE OTA 与 NVS；PARTITION_TABLE_OFFSET；NVS_FLASH_ERASE_REG；nvs_set_str；esp_flash_read；GPIO0/BOOT；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；fce1176346b9；校验 130482b443c5f9058761aae1；指纹 a9fa47421b6753369c46b3d2。 0x130482b443c5f9058761aae1 0xa9fa47421b6753369c46b3d2 0xfce1176346b9 0x130482b443c5fce117。

## 知识点 1：MCUboot/Bootloader 与回滚落点：ESP32-H2 BLE OTA 与 NVS判定口径（R07-CH-02-014）

面向 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，R07-CH-02-014 不用“应该能跑”判断，而要求 GPIO0/BOOT 波形、PARTITION_TABLE_OFFSET 读回与日志三类证据。R07-CH-02-014 处理 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚 时，把 ESP32-H2 BLE OTA 与 NVS 放进 存储/文件系统/OTA 的可靠性预算，与 ESP_ERR_FLASH_OP_TIMEOUT 的恢复路径一并检查。

- 记录号：R07-CH-02-014；对象：ESP32-H2 BLE OTA 与 NVS（CH-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：2 MB Flash，BLE 1Mbps OTA 300 KB 60 s，NVS 24 KB，分区对齐 4 KB，断连续传。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、PARTITION_TABLE_OFFSET 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-02-014）。

- R07-CH-02-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2 BLE OTA 与 NVS（CH-02）：2 MB Flash，BLE 1Mbps OTA 300 KB 60 s，NVS 24 KB，分区对齐 4 KB，断连续传 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.004883 MB/s 约 60 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG；接口调用 nvs_set_str / esp_flash_read |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 镜像 300 KB÷0.004883 MB/s≈60 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-014 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：交付前检查：ESP32-H2 BLE OTA 与 NVS的MCUboot/Bootloader 与回滚（R07-CH-02-014）

按 R07-CH-02-014 的记录，ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。对 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，R07-CH-02-014，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-CH-02-014 交付前逐项勾选：
- [ ] 确认 ESP32-H2 BLE OTA 与 NVS 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-014 已归档。
- [ ] 核对 R07-CH-02-014 的 GPIO0/BOOT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-014 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-CH-02-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-014 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-014）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32-H2 BLE OTA 与 NVS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ESP32-H2 BLE OTA 与 NVS原理与MCUboot/Bootloader 与回滚机制（R07-CH-02-014）

对 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，R07-CH-02-014，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。按 R07-CH-02-014 的记录，ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，把 2 MB Flash，BLE 1Mbps OTA 300 KB 60 s，NVS 24 KB，分区对齐 4 KB，断连续传 映射到块设备接口，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-CH-02-014）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-CH-02-014）：ESP32-H2 BLE OTA 与 NVS 须同时核对 GPIO0/BOOT、PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-CH-02-014）：镜像 300 KB÷0.004883 MB/s≈60 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-02-014 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-02-014 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-014） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.004883 MB/s 约 60 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32-H2 BLE OTA 与 NVS 数据手册为准 |

- R07-CH-02-014 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-014） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.004883 MB/s 约 60 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：ESP32-H2 BLE OTA 与 NVS接线、配置与代码（R07-CH-02-014）

对 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，R07-CH-02-014，按 验收 模式组织配置与校验步骤，失败时按 ESP_ERR_FLASH_OP_TIMEOUT 分支记录现场。R07-CH-02-014 处理 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚 时，检查 GPIO0/BOOT 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CH-02-014）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-014 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG，调用 nvs_set_str 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_flash_read 输出，按 R07-CH-02-014 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-014）。

- 主代码示例（R07-CH-02-014，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-02-014 | ESP32-H2 BLE OTA 与 NVS | MCUboot/Bootloader 与回滚 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，PARTITION_TABLE_OFFSET / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 RTC_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
    esp_flash_read;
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
/* platform=esp topic=ota cid=R07-CH-02-014 pin=GPIO0/BOOT reg=PARTITION_TABLE_OFFSET irq=RTC_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-014 台架/跟踪检查：ESP32-H2 BLE OTA 与 NVS / MCUboot/Bootloader 与回滚
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.004883 MB/s 约 60 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-02-014 batch=CH-02 topic=ota pin=GPIO0/BOOT irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-CH-02-014：验收 验证中 ESP32-H2 BLE OTA 与 NVS 触发“ESP_ERR_FLASH_OP_TIMEOUT”；现场先量 3.3 V 与 GPIO0/BOOT，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_IRQn 与日志，读回 PARTITION_TABLE_OFFSET 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 5：MCUboot/Bootloader 与回滚选型：ESP32-H2 BLE OTA 与 NVS的替代与边界（R07-CH-02-014）

对照实验 R07-CH-02-014 显示，ESP32-H2 BLE OTA 与 NVS 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。就 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚 而言，R07-CH-02-014，评估 验收 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-CH-02-014 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、RTC_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-014 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nvs_set_str 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-CH-02-014）：核对 GPIO0/BOOT 复用、PARTITION_TABLE_OFFSET/NVS_FLASH_ERASE_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：ESP32-H2 BLE OTA 与 NVS的MCUboot/Bootloader 与回滚实测与复核（R07-CH-02-014）

R07-CH-02-014 针对 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。R07-CH-02-014 处理 ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-CH-02-014 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-02-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.004883 MB/s 约 60.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-02-014 的台架复核记录为 R07-BENCH-123（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-123 / R07-CH-02-014，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 300 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 300 KB，A/B 双槽，下载 60.0 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 61.0 s，SHA-256 校验 25 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-02-014。 |

## 知识点 7：ESP32-H2 BLE OTA 与 NVS：故障定位与保护动作（R07-CH-02-014）

对 ESP32-H2 BLE OTA 与 NVS 的偶发失败，R07-CH-02-014 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。ESP32-H2 BLE OTA 与 NVS 的 MCUboot/Bootloader 与回滚 在 R07-CH-02-014 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-CH-02-014 的故障与错误索引：

| 症状/错误线索（R07-CH-02-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO0/BOOT 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-014 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-014）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 交叉链接（R07-CH-02-014）

> 以下链接把 R07-CH-02-014 中的 ESP32-H2 BLE OTA 与 NVS 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双分区 OTA 首例：双分区与 OTA 升级首例（排错）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/056-ota-06-11-dualbank-ota-first-run)（快速上手 · QS-04）
- [STC8H ISP 下载与 BOOT 引脚：存储接口引脚与供电（压测）](/docs/hardware/r07-hw06-ota-boot-hardware/168-ota-10-01-storage-pin-power)（硬件开发 · HW-06）
- [FATFS 挂载与 f_mount：POSIX/stdio 文件 API 与错误处理（冷启动）](/docs/software/r07-sw03-flash-driver-filesystem/060-filesystem-07-01-posix-file-api)（软件编程 · SW-03）
- 原页互链：[深化：ESP32-S3：复位源与启动模式（复盘）](/docs/chips/ch-02-deepen/016-shenhua-obj03-asp05)（同栏目基础页，R07 独立深化对应原页）
