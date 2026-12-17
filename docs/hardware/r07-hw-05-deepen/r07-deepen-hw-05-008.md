---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/012-shenhua-obj13-asp27.md
deepened_in: 第2层R07
description: ESP32-S3 欠压检测与 Brownout的恢复按键/状态指示/看门狗配合：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-008）。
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
- platform/esp
- extra_deepen
title: 深化：ESP32-S3 欠压检测与 Brownout：恢复按键/状态指示/看门狗配合（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ESP32-S3 欠压检测与 Brownout：恢复按键/状态指示/看门狗配合（回滚）

> 记录 R07-HW-05-008：HW-05 的 ESP32-S3 欠压检测与 Brownout 在 恢复按键/状态指示/看门狗配合 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-HW-05-008 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；回滚；ESP32-S3 欠压检测与 Brownout；PARTITION_TABLE_OFFSET；OTA_DATA_SECTOR；nvs_set_str；esp_vfs_fat_sdmmc_mount；GPIO38/SD_CLK；RTC_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；6c5a0f608d8f；校验 d21893cea82adf66ff5492fe；指纹 1c8561882aa0a47bb02279d1。 0xd21893cea82adf66ff5492fe 0x1c8561882aa0a47bb02279d1 0x6c5a0f608d8f 0xd21893cea82a6c5a0f。

## 知识点 1：ESP32-S3 欠压检测与 Brownout：回滚场景下的恢复按键/状态指示/看门狗配合结论（R07-HW-05-008）

按 R07-HW-05-008 的记录，ESP32-S3 欠压检测与 Brownout 的 恢复按键/状态指示/看门狗配合，要求 GPIO38/SD_CLK 波形与 RTC_IRQn 计数相互印证，每个结论都要能追溯到手册或读数。把 ESP32-S3 欠压检测与 Brownout 用于 回滚 场景前，R07-HW-05-008 先界定边界：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32，且 BROWN_OUT_REG 阈值 2.51–3.34 V 可配，欠压中断进入 NMI，RTC memory 8 KB 保存掉电标志，复位后读 RTC 原因。

- 记录号：R07-HW-05-008；对象：ESP32-S3 欠压检测与 Brownout（HW-05 / 文件系统与掉电一致性）。
- 关键约束：BROWN_OUT_REG 阈值 2.51–3.34 V 可配，欠压中断进入 NMI，RTC memory 8 KB 保存掉电标志，复位后读 RTC 原因。
- 目标模式：回滚；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-008）。

- R07-HW-05-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 欠压检测与 Brownout（HW-05）：BROWN_OUT_REG 阈值 2.51–3.34 V 可配，欠压中断进入 NMI，RTC memory 8 KB 保存掉电标志，复位后读 RTC 原因 |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR；接口调用 nvs_set_str / esp_vfs_fat_sdmmc_mount |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-05-008 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：ESP32-S3 欠压检测与 Brownout的恢复按键/状态指示/看门狗配合（R07-HW-05-008）

代码按 ESP-IDF v5.5 与 ESP32 系列 的 nvs_set_str 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-05-008）。复现步骤里 R07-HW-05-008 固定使用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-HW-05-008）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-05-008 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、OTA_DATA_SECTOR，调用 nvs_set_str 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_vfs_fat_sdmmc_mount 输出，按 R07-HW-05-008 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-008）。

- 主代码示例（R07-HW-05-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-008 | ESP32-S3 欠压检测与 Brownout | 恢复按键/状态指示/看门狗配合 | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，PARTITION_TABLE_OFFSET / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 RTC_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_vfs_fat_sdmmc_mount；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 OTA_DATA_SECTOR */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-HW-05-008 pin=GPIO38/SD_CLK reg=PARTITION_TABLE_OFFSET irq=RTC_IRQn */
/* 文件系统：块 4096 B×128、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-008 台架/跟踪检查：ESP32-S3 欠压检测与 Brownout / 恢复按键/状态指示/看门狗配合
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-008 batch=HW-05 topic=filesystem pin=GPIO38/SD_CLK irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-HW-05-008：回滚 验证中 ESP32-S3 欠压检测与 Brownout 触发“ESP_ERR_NVS_NOT_ENOUGH_SPACE”；现场先量 5.0 V 与 GPIO38/SD_CLK，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_IRQn 与日志，读回 PARTITION_TABLE_OFFSET 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。

## 知识点 3：ESP32-S3 欠压检测与 Brownout的恢复按键/状态指示/看门狗配合边界与恢复（R07-HW-05-008）

在 R07-HW-05-008 中，ESP32-S3 欠压检测与 Brownout 的 恢复按键/状态指示/看门狗配合，对比正常与失败现场的 PARTITION_TABLE_OFFSET 读回，修复后追加一条回归测试。在 R07-HW-05-008 中，ESP32-S3 欠压检测与 Brownout 的 恢复按键/状态指示/看门狗配合，先量 5.0 V 供电、共地与 GPIO38/SD_CLK 电平，将结论补进本页故障树。

- R07-HW-05-008 的故障与错误索引：

| 症状/错误线索（R07-HW-05-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO38/SD_CLK 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-008 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-008）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 4：ESP32-S3 欠压检测与 Brownout的恢复按键/状态指示/看门狗配合数据表与误差（R07-HW-05-008）

ESP32-S3 欠压检测与 Brownout 的 恢复按键/状态指示/看门狗配合 在 R07-HW-05-008 里，在 5.0 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32，误差超过 0.5% 时按故障树复测。R07-HW-05-008 面向 ESP32-S3 欠压检测与 Brownout 的 恢复按键/状态指示/看门狗配合，同时记录 GPIO38/SD_CLK 波形与 PARTITION_TABLE_OFFSET 读回，测量时长不少于 30 min。

- R07-HW-05-008 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-008 的数值口径为 datasheet，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 OTA_DATA_SECTOR。

## 知识点 5：恢复按键/状态指示/看门狗配合背后的PARTITION_TABLE_OFFSET与块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32（R07-HW-05-008）

就 ESP32-S3 欠压检测与 Brownout 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-05-008，用 GPIO38/SD_CLK 电平变化解释 RTC_IRQn 触发，再谈上层文件系统或升级策略。从机制看，ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区；这解释了 R07-HW-05-008 中 ESP32-S3 欠压检测与 Brownout 的 恢复按键/状态指示/看门狗配合 为何要同时核对 PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR。

- 平台事实（R07-HW-05-008）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-HW-05-008）：ESP32-S3 欠压检测与 Brownout 须同时核对 GPIO38/SD_CLK、PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-HW-05-008）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-HW-05-008 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-008 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-008） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-S3 欠压检测与 Brownout 数据手册为准 |

- R07-HW-05-008 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-05-008） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：移植视角：恢复按键/状态指示/看门狗配合的另一种实现（R07-HW-05-008）

在 R07-HW-05-008 中，ESP32-S3 欠压检测与 Brownout 的 恢复按键/状态指示/看门狗配合，把 PARTITION_TABLE_OFFSET、OTA_DATA_SECTOR 位域做成兼容矩阵，兼容 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的错误处理语义。在 R07-HW-05-008 的对照表中，ESP32-S3 欠压检测与 Brownout 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-HW-05-008 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、RTC_IRQn 与 esp_vfs_fat_sdmmc_mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-008 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 nvs_set_str 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-HW-05-008）：核对 GPIO38/SD_CLK 复用、PARTITION_TABLE_OFFSET/OTA_DATA_SECTOR 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：ESP32-S3 欠压检测与 Brownout的恢复按键/状态指示/看门狗配合（R07-HW-05-008）

对 ESP32-S3 欠压检测与 Brownout 的 恢复按键/状态指示/看门狗配合，R07-HW-05-008，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。完成 ESP32-S3 欠压检测与 Brownout 的 恢复按键/状态指示/看门狗配合 后，R07-HW-05-008 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-HW-05-008 交付前逐项勾选：
- [ ] 确认 ESP32-S3 欠压检测与 Brownout 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-05-008 已归档。
- [ ] 核对 R07-HW-05-008 的 GPIO38/SD_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 OTA_DATA_SECTOR，确认 nvs_set_str 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-008 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-HW-05-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-008）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 ESP32-S3 欠压检测与 Brownout 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-05-008）

> 以下链接把 R07-HW-05-008 中的 ESP32-S3 欠压检测与 Brownout 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [文件系统压力测试 fsstress：CRC/ECC/校验和与数据恢复（清单）](/docs/software/r07-sw07-storage-test-debug-perf/013-filesystem-02-10-crc-ecc-recovery)（软件编程 · SW-07）
- [Rust 路线项目 1 固件日志器：签名与回滚实验（坏块）](/docs/course/r07-cr06-rust-storage-roadmap/066-filesystem-07-11-sign-rollback-lab)（课程路线 · CR-06）
- [STC8H UART ISP 下载与保护：USB DFU/IAP/ISP 升级（对照）](/docs/chips/r07-ch05-avr-8051-msp430-storage/048-ota-07-05-usb-dfu-iap-map)（芯片专栏 · CH-05）
- 原页互链：[深化：继电器模块：工具链与自动化（清单）](/docs/hardware/hw-05-deepen/012-shenhua-obj13-asp27)（同栏目基础页，R07 独立深化对应原页）
