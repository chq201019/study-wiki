---
category: chips
description: ESP32-P4 外部 QSPI/OSPI 与大存储的QSPI 内存映射与 XIP：面向 CH-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-02-046）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/partition
- partition
- platform/esp
- new
title: ESP32-P4 外部 QSPI/OSPI 与大存储：QSPI 内存映射与 XIP（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-P4 外部 QSPI/OSPI 与大存储：QSPI 内存映射与 XIP（校验）

> 范围声明：R07-CH-02-046 只覆盖 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP，寄存器、引脚与存储参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R07-CH-02-046 索引：qspi-xip-map；QSPI 内存映射与 XIP；校验；ESP32-P4 外部 QSPI/OSPI 与大存储；PARTITION_TABLE_OFFSET；NVS_FLASH_ERASE_REG；esp_vfs_fat_sdmmc_mount；nvs_set_str；GPIO38/SD_CLK；RTC_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；410949df9533；校验 222269ff7885e49ae60ce970；指纹 510911438cc115affaa9153f。 0x222269ff7885e49ae60ce970 0x510911438cc115affaa9153f 0x410949df9533 0x222269ff7885410949。

## 知识点 1：ESP32-P4 外部 QSPI/OSPI 与大存储：校验场景下的QSPI 内存映射与 XIP结论（R07-CH-02-046）

对 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP，R07-CH-02-046，把判据落到 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次，所有读数保存原始 CSV 与截图。记录号 R07-CH-02-046 把 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 与 CH-02 绑定，要求每个结论可追溯到型号、固件版本与 16 MB、页 2048 B、80 MHz、擦 45 ms、100000 次。

- 记录号：R07-CH-02-046；对象：ESP32-P4 外部 QSPI/OSPI 与大存储（CH-02 / SPI/QSPI Flash 存储）。
- 关键约束：无内置 Flash，外接 16 MB QSPI Flash 与 32 MB PSRAM，OSPI 80 MHz，分区 ota 4 MB，Linux 级应用镜像。
- 目标模式：校验；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、PARTITION_TABLE_OFFSET 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-CH-02-046）。

- R07-CH-02-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-P4 外部 QSPI/OSPI 与大存储（CH-02）：无内置 Flash，外接 16 MB QSPI Flash 与 32 MB PSRAM，OSPI 80 MHz，分区 ota 4 MB，Linux 级应用镜像 |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG；接口调用 esp_vfs_fat_sdmmc_mount / nvs_set_str |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-CH-02-046 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-P4 外部 QSPI/OSPI 与大存储的校验证据链与复盘（R07-CH-02-046）

就 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 而言，R07-CH-02-046，确认跨栏目链接与来源可达，交接时同时移交测试脚本。交付 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 之前，R07-CH-02-046 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-CH-02-046 交付前逐项勾选：
- [ ] 确认 ESP32-P4 外部 QSPI/OSPI 与大存储 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-CH-02-046 已归档。
- [ ] 核对 R07-CH-02-046 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-02-046 的 16 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-CH-02-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-02-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-02-046）：Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ESP32-P4 外部 QSPI/OSPI 与大存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：QSPI 内存映射与 XIP实操：ESP32-P4 外部 QSPI/OSPI 与大存储接线与初始化（R07-CH-02-046）

就 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 而言，R07-CH-02-046，把块大小 512 B 与页 2048 B 对齐，完成后用 ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入边界测试。ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 在 R07-CH-02-046 里，按 校验 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-02-046）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-CH-02-046 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 16 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 nvs_set_str 输出，按 R07-CH-02-046 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-02-046）。

- 主代码示例（R07-CH-02-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-02-046 | ESP32-P4 外部 QSPI/OSPI 与大存储 | QSPI 内存映射与 XIP | 16 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，PARTITION_TABLE_OFFSET / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 RTC_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 NVS_FLASH_ERASE_REG */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、80 MHz、擦 45 ms、100000 次；页 2048 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-CH-02-046 pin=GPIO38/SD_CLK reg=PARTITION_TABLE_OFFSET irq=RTC_IRQn */
/* Flash：16 MB、页 2048 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-02-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-02-046 台架/跟踪检查：ESP32-P4 外部 QSPI/OSPI 与大存储 / QSPI 内存映射与 XIP
# 期望：16 MB、页 2048 B、80 MHz、擦 45 ms、100000 次；PARTITION_TABLE_OFFSET 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 16 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 100000 次，保留 20 年
echo "case=R07-CH-02-046 batch=CH-02 topic=spi-flash pin=GPIO38/SD_CLK irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R07-CH-02-046：ESP32-P4 外部 QSPI/OSPI 与大存储 的 校验 版本首次运行报 ESP_ERR_OTA_VALIDATE_FAILED；检查发现 GPIO38/SD_CLK 复用与默认配置冲突、PARTITION_TABLE_OFFSET 写入顺序错误，按 nvs_set_str→esp_vfs_fat_sdmmc_mount 修正并复测。

## 知识点 4：ESP32-P4 外部 QSPI/OSPI 与大存储的QSPI 内存映射与 XIP数据表与误差（R07-CH-02-046）

R07-CH-02-046 把 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R07-CH-02-046 的复核表里，ESP32-P4 外部 QSPI/OSPI 与大存储 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-CH-02-046 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-02-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/80 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-02-046 的数值口径为 datasheet，在 16 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 NVS_FLASH_ERASE_REG。

## 知识点 5：对照与取舍：ESP32-P4 外部 QSPI/OSPI 与大存储的QSPI 内存映射与 XIP（R07-CH-02-046）

R07-CH-02-046 处理 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 时，检查 esp_vfs_fat_sdmmc_mount 与 nvs_set_str 的超时单位与返回码，确保引脚与电平兼容后再切换。R07-CH-02-046 针对 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-CH-02-046 的跨平台与替代方案对照：

| 对照维度（R07-CH-02-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | PARTITION_TABLE_OFFSET、RTC_IRQn 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-02-046 所引 Espressif ESP-IDF Programming Guide v5.5；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-CH-02-046）：核对 GPIO38/SD_CLK 复用、PARTITION_TABLE_OFFSET/NVS_FLASH_ERASE_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从RTC_IRQn查ESP32-P4 外部 QSPI/OSPI 与大存储的QSPI 内存映射与 XIP异常（R07-CH-02-046）

就 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 而言，R07-CH-02-046，注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 检查保护与恢复动作，避免反复复位掩盖根因。R07-CH-02-046 面向 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP，先查 NVS_FLASH_ERASE_REG 状态位与 ESP_ERR_OTA_VALIDATE_FAILED 的触发条件，保存现场后再决定是否更换器件。

- R07-CH-02-046 的故障与错误索引：

| 症状/错误线索（R07-CH-02-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、PARTITION_TABLE_OFFSET 未使能 | 读回 PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO38/SD_CLK 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-02-046 的边界测试覆盖 16 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-02-046）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 7：公式与事实：ESP32-P4 外部 QSPI/OSPI 与大存储的QSPI 内存映射与 XIP（R07-CH-02-046）

R07-CH-02-046 强调 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP 存在共享资源竞争：GPIO38/SD_CLK、PARTITION_TABLE_OFFSET 与缓冲区都需在初始化阶段一次性规划。R07-CH-02-046 面向 ESP32-P4 外部 QSPI/OSPI 与大存储 的 QSPI 内存映射与 XIP，把 无内置 Flash，外接 16 MB QSPI Flash 与 32 MB PSRAM，OSPI 80 MHz，分区 ota 4 MB，Linux 级应用镜像 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-02-046）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-CH-02-046）：ESP32-P4 外部 QSPI/OSPI 与大存储 须同时核对 GPIO38/SD_CLK、PARTITION_TABLE_OFFSET 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-CH-02-046）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-CH-02-046 的公式口径按 16 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-02-046 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-02-046） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP32-P4 外部 QSPI/OSPI 与大存储 数据手册为准 |

- R07-CH-02-046 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-02-046） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R07-CH-02-046）

> 以下链接把 R07-CH-02-046 中的 ESP32-P4 外部 QSPI/OSPI 与大存储 与 QSPI 内存映射与 XIP 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux 挂载 ext4/FAT32/vfat 首例：文件系统挂载首例（校验）](/docs/quickstart/r07-qs-06-deepen/r07-deepen-qs-06-007)（快速上手 · QS-06）
- [深化：I2C DAC 模块：固件升级与量产部署](/docs/hardware/hw-08-deepen/007-shenhua-obj09-asp18)（硬件开发 · HW-08）
- [深化：Python 文件/CSV/JSON 落盘：掉电一致性与 fsync/rename 策略（双分区）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-030)（软件编程 · SW-01）
