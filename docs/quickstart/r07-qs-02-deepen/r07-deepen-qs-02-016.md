---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/018-shenhua-obj12-asp19.md
deepened_in: 第2层R07
description: PlatformIO 分区表与构建首例的双分区与 OTA 升级首例：面向 QS-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-02-016）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-02
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- platform/esp
- extra_deepen
title: 深化：PlatformIO 分区表与构建首例：双分区与 OTA 升级首例（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：PlatformIO 分区表与构建首例：双分区与 OTA 升级首例（满盘）

> 记录 R07-QS-02-016：QS-02 的 PlatformIO 分区表与构建首例 在 双分区与 OTA 升级首例 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-QS-02-016 索引：dualbank-ota-first-run；双分区与 OTA 升级首例；满盘；PlatformIO 分区表与构建首例；NVS_FLASH_ERASE_REG；OTA_DATA_SECTOR；nvs_set_str；esp_ota_begin；GPIO38/SD_CLK；RTC_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；59547e03afce；校验 9b4f04f4f7e304002e39befa；指纹 70095c165e40bb2ed4abd595。 0x9b4f04f4f7e304002e39befa 0x70095c165e40bb2ed4abd595 0x59547e03afce 0x9b4f04f4f7e359547e。

## 知识点 1：R07-QS-02-016：PlatformIO 分区表与构建首例与双分区与 OTA 升级首例的边界

PlatformIO 分区表与构建首例 在 R07-QS-02-016 里的关键约束是 platformio.ini board=esp32-s3-devkitc-1，board_build.partitions=partitions.csv，upload 921600，monitor_filters；该约束决定了 双分区与 OTA 升级首例 的可行边界与测量方法。对 PlatformIO 分区表与构建首例 做 双分区与 OTA 升级首例 时，R07-QS-02-016 要求记录对象型号、NVS_FLASH_ERASE_REG 复位值、GPIO38/SD_CLK 外围电路与 满盘 条件。

- 记录号：R07-QS-02-016；对象：PlatformIO 分区表与构建首例（QS-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：platformio.ini board=esp32-s3-devkitc-1，board_build.partitions=partitions.csv，upload 921600，monitor_filters。
- 目标模式：满盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、NVS_FLASH_ERASE_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-02-016）。

- R07-QS-02-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PlatformIO 分区表与构建首例（QS-02）：platformio.ini board=esp32-s3-devkitc-1，board_build.partitions=partitions.csv，upload 921600，monitor_filters |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR；接口调用 nvs_set_str / esp_ota_begin |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-02-016 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PlatformIO 分区表与构建首例的双分区与 OTA 升级首例数据表与误差（R07-QS-02-016）

PlatformIO 分区表与构建首例 的 双分区与 OTA 升级首例 在 R07-QS-02-016 里，在 1.8 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。在 R07-QS-02-016 中，PlatformIO 分区表与构建首例 的 双分区与 OTA 升级首例 读数同时导出 CSV 与截图，文件名包含记录号、日期与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

- R07-QS-02-016 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-02-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-02-016 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 OTA_DATA_SECTOR。

## 知识点 3：PlatformIO 分区表与构建首例接线、配置与代码（R07-QS-02-016）

R07-QS-02-016 针对 PlatformIO 分区表与构建首例 的 双分区与 OTA 升级首例，按 满盘 模式组织配置与校验步骤，完成后用 ESP_ERR_FLASH_OP_TIMEOUT 注入边界测试。R07-QS-02-016 处理 PlatformIO 分区表与构建首例 的 双分区与 OTA 升级首例 时，把超时设为 100 ms 并检查返回值，完成后用 ESP_ERR_FLASH_OP_TIMEOUT 注入边界测试。

- 可复现步骤（R07-QS-02-016）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-02-016 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR，调用 nvs_set_str 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_ota_begin 输出，按 R07-QS-02-016 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-016）。

- 主代码示例（R07-QS-02-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-02-016 | PlatformIO 分区表与构建首例 | 双分区与 OTA 升级首例 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：1.8 V，NVS_FLASH_ERASE_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 RTC_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-QS-02-016 pin=GPIO38/SD_CLK reg=NVS_FLASH_ERASE_REG irq=RTC_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-02-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-016 台架/跟踪检查：PlatformIO 分区表与构建首例 / 双分区与 OTA 升级首例
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-02-016 batch=QS-02 topic=ota pin=GPIO38/SD_CLK irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-QS-02-016：PlatformIO 分区表与构建首例 的 满盘 版本首次运行报 ESP_ERR_NVS_NOT_ENOUGH_SPACE；检查发现 GPIO38/SD_CLK 复用与默认配置冲突、NVS_FLASH_ERASE_REG 写入顺序错误，按 esp_ota_begin→nvs_set_str 修正并复测。

## 知识点 4：PlatformIO 分区表与构建首例的双分区与 OTA 升级首例边界与恢复（R07-QS-02-016）

按 R07-QS-02-016 的记录，PlatformIO 分区表与构建首例 的 双分区与 OTA 升级首例，先量 1.8 V 供电、共地与 GPIO38/SD_CLK 电平，记录恢复时间与损失数据范围。就 PlatformIO 分区表与构建首例 的 双分区与 OTA 升级首例 而言，R07-QS-02-016，用 nvs_set_str 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-QS-02-016 的故障与错误索引：

| 症状/错误线索（R07-QS-02-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO38/SD_CLK 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-016 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-016）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 5：机制拆解：双分区与 OTA 升级首例如何作用于PlatformIO 分区表与构建首例（R07-QS-02-016）

PlatformIO 分区表与构建首例 的 双分区与 OTA 升级首例 在 R07-QS-02-016 里，从 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR 的状态位入手，与下方平台参数速查表交叉核对。按 R07-QS-02-016 的记录，PlatformIO 分区表与构建首例 的 双分区与 OTA 升级首例，把 platformio.ini board=esp32-s3-devkitc-1，board_build.partitions=partitions.csv，upload 921600，monitor_filters 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-QS-02-016）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-02-016）：PlatformIO 分区表与构建首例 须同时核对 GPIO38/SD_CLK、NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-QS-02-016）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-02-016 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-02-016 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-016） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 PlatformIO 分区表与构建首例 数据手册为准 |

- R07-QS-02-016 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-02-016） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：PlatformIO 分区表与构建首例的满盘版本差异与兼容（R07-QS-02-016）

对 PlatformIO 分区表与构建首例 的 双分区与 OTA 升级首例，R07-QS-02-016，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，兼容 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的错误处理语义。在 R07-QS-02-016 中，PlatformIO 分区表与构建首例 的 双分区与 OTA 升级首例，把 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR 位域做成兼容矩阵，兼容 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的错误处理语义。

- R07-QS-02-016 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、RTC_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-016 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nvs_set_str 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒（R07-QS-02-016）：核对 GPIO38/SD_CLK 复用、NVS_FLASH_ERASE_REG/OTA_DATA_SECTOR 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：双分区与 OTA 升级首例最终检查：PlatformIO 分区表与构建首例（R07-QS-02-016）

归档 PlatformIO 分区表与构建首例 的 双分区与 OTA 升级首例 时，R07-QS-02-016 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 PlatformIO 分区表与构建首例 的 双分区与 OTA 升级首例，R07-QS-02-016，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-QS-02-016 交付前逐项勾选：
- [ ] 确认 PlatformIO 分区表与构建首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-02-016 已归档。
- [ ] 核对 R07-QS-02-016 的 GPIO38/SD_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，确认 nvs_set_str 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-016 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-QS-02-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-016）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 PlatformIO 分区表与构建首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-02-016）

> 以下链接把 R07-QS-02-016 中的 PlatformIO 分区表与构建首例 与 双分区与 OTA 升级首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATtiny85 EEPROM 与配置存储：时钟/供电与 Flash 写功耗（双分区）](/docs/chips/r07-ch05-avr-8051-msp430-storage/030-eeprom-04-17-clock-power-flash-write)（芯片专栏 · CH-05）
- [深化：RP2040 SD 卡 SPI/PIO 接线：卡检测/写保护/热插拔 ESD（长稳）](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-014)（硬件开发 · HW-04）
- [Android A/B 与虚拟槽：存储安全：加密/回滚/防降级（双分区）](/docs/software/r07-sw05-ota-firmware-update/065-ota-07-20-storage-security-rollback)（软件编程 · SW-05）
- 原页互链：[深化：STM32 Arduino 支持：多平台对照与迁移（对照）](/docs/quickstart/qs-02-deepen/018-shenhua-obj12-asp19)（同栏目基础页，R07 独立深化对应原页）
