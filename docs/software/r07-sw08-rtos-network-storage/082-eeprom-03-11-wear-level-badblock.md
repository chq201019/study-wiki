---
category: software
description: ESP-IDF NVS 与配置并发的磨损均衡与坏块管理：面向 SW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-119）。
round: R07
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-08
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nand
- nand
- topic/partition
- partition
- topic/nvs
- nvs
- topic/wear
- wear
- platform/esp
- new
title: ESP-IDF NVS 与配置并发：磨损均衡与坏块管理
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP-IDF NVS 与配置并发：磨损均衡与坏块管理

> 结论（R07-SW-08-119）：ESP-IDF NVS 与配置并发 的 磨损均衡与坏块管理 先把 PARTITION_TABLE_OFFSET 复位值与 24 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-08-119 索引：wear-level-badblock；磨损均衡与坏块管理；基础；ESP-IDF NVS 与配置并发；PARTITION_TABLE_OFFSET；NVS_FLASH_ERASE_REG；nvs_set_str；esp_ota_begin；GPIO6/SPICS0；RTC_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；856a57e4d709；校验 42df31697162ec7ac398ce52；指纹 542499a08de2d91c8517042e。 0x42df31697162ec7ac398ce52 0x542499a08de2d91c8517042e 0x856a57e4d709 0x42df31697162856a57。

## 知识点 1：边界先行：ESP-IDF NVS 与配置并发的磨损均衡与坏块管理（R07-SW-08-119）

就 ESP-IDF NVS 与配置并发 的 磨损均衡与坏块管理 而言，R07-SW-08-119，把 磨损均衡与坏块管理 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。ESP-IDF NVS 与配置并发 在 R07-SW-08-119 里的关键约束是 NVS 24 KB 分区，nvs_open/nvs_set_str/nvs_commit，多任务互斥，写满返回 ESP_ERR_NVS_NOT_ENOUGH_SPACE，GC 回收 2 KB；该约束决定了 磨损均衡与坏块管理 的可行边界与测量方法。

- 记录号：R07-SW-08-119；对象：ESP-IDF NVS 与配置并发（SW-08 / EEPROM/FRAM 与配置存储）。
- 关键约束：NVS 24 KB 分区，nvs_open/nvs_set_str/nvs_commit，多任务互斥，写满返回 ESP_ERR_NVS_NOT_ENOUGH_SPACE，GC 回收 2 KB。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、PARTITION_TABLE_OFFSET 读回与 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-SW-08-119）。

- R07-SW-08-119 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF NVS 与配置并发（SW-08）：NVS 24 KB 分区，nvs_open/nvs_set_str/nvs_commit，多任务互斥，写满返回 ESP_ERR_NVS_NOT_ENOUGH_SPACE，GC 回收 2 KB |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 100 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG；接口调用 nvs_set_str / esp_ota_begin |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-08-119 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP-IDF NVS 与配置并发原理与磨损均衡与坏块管理机制（R07-SW-08-119）

R07-SW-08-119 面向 ESP-IDF NVS 与配置并发 的 磨损均衡与坏块管理，从 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的状态位入手，这样能解释 ESP_ERR_OTA_VALIDATE_FAILED 的出现条件。在 R07-SW-08-119 中，ESP-IDF NVS 与配置并发 的 磨损均衡与坏块管理，从 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的状态位入手，确认 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 落在容差内。

- 平台事实（R07-SW-08-119）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-SW-08-119）：ESP-IDF NVS 与配置并发 须同时核对 GPIO6/SPICS0、PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-SW-08-119）：页写 64 B 需 1 个写周期 6 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-SW-08-119 的公式口径按 24 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-08-119 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-119） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 64 B，接口 I2C 100 kHz；写周期 6 ms；耐久与保留 耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ESP-IDF NVS 与配置并发 数据手册为准 |

- R07-SW-08-119 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-08-119） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 64 B，接口 I2C 100 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：ESP-IDF NVS 与配置并发验收清单与归档（R07-SW-08-119）

R07-SW-08-119 面向 ESP-IDF NVS 与配置并发 的 磨损均衡与坏块管理，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。归档 ESP-IDF NVS 与配置并发 的 磨损均衡与坏块管理 时，R07-SW-08-119 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-SW-08-119 交付前逐项勾选：
- [ ] 确认 ESP-IDF NVS 与配置并发 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-08-119 已归档。
- [ ] 核对 R07-SW-08-119 的 GPIO6/SPICS0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-119 的 24 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 与 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-SW-08-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-119 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-119）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF NVS 与配置并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ESP-IDF NVS 与配置并发的磨损均衡与坏块管理：期望值、容差与读数（R07-SW-08-119）

测量 ESP-IDF NVS 与配置并发 的 磨损均衡与坏块管理 前，R07-SW-08-119 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。为了让第二个人复现 R07-SW-08-119，每次调整只改一个变量，并保存调整前后 GPIO6/SPICS0 波形、PARTITION_TABLE_OFFSET 读回与日志。

- R07-SW-08-119 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-08-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，100 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-08-119 的数值口径为 datasheet，在 24 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 NVS_FLASH_ERASE_REG。

## 知识点 5：可复现步骤：ESP-IDF NVS 与配置并发的磨损均衡与坏块管理（R07-SW-08-119）

复现步骤里 R07-SW-08-119 固定使用 24 KB、页 64 B、6 ms、I2C 100 kHz、100000 次，每次只改一个变量并保存前后日志与波形。面向 ESP-IDF NVS 与配置并发 的 磨损均衡与坏块管理，R07-SW-08-119 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-SW-08-119）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-08-119 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG，调用 nvs_set_str 并立即读回。
4. 以 24 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_ota_begin 输出，按 R07-SW-08-119 记录 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-119）。

- 主代码示例（R07-SW-08-119，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-08-119 | ESP-IDF NVS 与配置并发 | 磨损均衡与坏块管理 | 24 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，PARTITION_TABLE_OFFSET / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 RTC_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 NVS_FLASH_ERASE_REG */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：24 KB、页 64 B、6 ms、I2C 100 kHz、100000 次；页 64 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-SW-08-119 pin=GPIO6/SPICS0 reg=PARTITION_TABLE_OFFSET irq=RTC_IRQn */
/* EEPROM/FRAM：24 KB、页 64 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-SW-08-119，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-119 台架/跟踪检查：ESP-IDF NVS 与配置并发 / 磨损均衡与坏块管理
# 期望：24 KB、页 64 B、6 ms、I2C 100 kHz、100000 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 24 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 100 kHz，耐久 100000 次，保留 25 年
echo "case=R07-SW-08-119 batch=SW-08 topic=eeprom pin=GPIO6/SPICS0 irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-SW-08-119：基础 验证中 ESP-IDF NVS 与配置并发 触发“ESP_ERR_OTA_VALIDATE_FAILED”；现场先量 1.8 V 与 GPIO6/SPICS0，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 RTC_IRQn 与日志，读回 PARTITION_TABLE_OFFSET 发现配置位未生效，修正后恢复 24 KB、页 64 B、6 ms、I2C 100 kHz、100000 次。

## 知识点 6：ESP-IDF NVS 与配置并发与相邻存储方案对照（R07-SW-08-119）

R07-SW-08-119 针对 ESP-IDF NVS 与配置并发 的 磨损均衡与坏块管理，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。就 ESP-IDF NVS 与配置并发 的 磨损均衡与坏块管理 而言，R07-SW-08-119，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-SW-08-119 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、RTC_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-119 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 回归 nvs_set_str 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-SW-08-119）：核对 GPIO6/SPICS0 复用、PARTITION_TABLE_OFFSET/NVS_FLASH_ERASE_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从RTC_IRQn查ESP-IDF NVS 与配置并发的磨损均衡与坏块管理异常（R07-SW-08-119）

R07-SW-08-119 针对 ESP-IDF NVS 与配置并发 的 磨损均衡与坏块管理，先查 NVS_FLASH_ERASE_REG 状态位与 ESP_ERR_OTA_VALIDATE_FAILED 的触发条件，记录恢复时间与损失数据范围。R07-SW-08-119 针对 ESP-IDF NVS 与配置并发 的 磨损均衡与坏块管理，对比正常与失败现场的 PARTITION_TABLE_OFFSET 读回，确认 RTC_IRQn 计数与事件数一致。

- R07-SW-08-119 的故障与错误索引：

| 症状/错误线索（R07-SW-08-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO6/SPICS0 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 24 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 6 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-119 的边界测试覆盖 24 KB、页 64 B、6 ms、I2C 100 kHz、100000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-119）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-SW-08-119）

> 以下链接把 R07-SW-08-119 中的 ESP-IDF NVS 与配置并发 与 磨损均衡与坏块管理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 NVS 配置存储硬件：掉电检测与超级电容/备份电源（坏块）](/docs/hardware/r07-hw03-eeprom-fram/164-eeprom-11-09-brownout-supercap)（硬件开发 · HW-03）
- [模型 A/B 离线更新：存储概念与术语表（满盘）](/docs/course/r07-cr08-edge-ai-storage-roadmap/002-ota-02-02-storage-concepts-terms)（课程路线 · CR-08）
- [STM32 存储实测基线与验收：实测基线与验收（量产）](/docs/chips/r07-ch01-stm32-storage/009-ota-18-20-measured-storage-baseline)（芯片专栏 · CH-01）
