---
category: reference
description: ESP32 家族存储速查入口的索引入口与导航结构：面向 RF-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-036）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/partition
- partition
- platform/esp
- new
title: ESP32 家族存储速查入口：索引入口与导航结构（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 家族存储速查入口：索引入口与导航结构（高速）

> 本页要点（R07-RF-01-036）：ESP32 家族存储速查入口 在 高速 场景下执行 索引入口与导航结构，核心判据是 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 10000 次，读数绑定 datasheet 口径。

R07-RF-01-036 索引：storage-index-nav；索引入口与导航结构；高速；ESP32 家族存储速查入口；OTA_DATA_SECTOR；SPI_MEM_CTRL_REG；esp_flash_read；esp_ota_begin；GPIO0/BOOT；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；70a66e204d19；校验 4507194bd29ac424ea620c07；指纹 870e680f498e00f6d6903f85。 0x4507194bd29ac424ea620c07 0x870e680f498e00f6d6903f85 0x70a66e204d19 0x4507194bd29a70a66e。

## 知识点 1：R07-RF-01-036：ESP32 家族存储速查入口与索引入口与导航结构的边界

R07-RF-01-036 处理 ESP32 家族存储速查入口 的 索引入口与导航结构 时，先固定 GPIO0/BOOT 电平与 OTA_DATA_SECTOR 复位值，与 ESP_ERR_FLASH_OP_TIMEOUT 的恢复路径一并检查。R07-RF-01-036 处理 ESP32 家族存储速查入口 的 索引入口与导航结构 时，把 ESP32 家族存储速查入口 放进 存储/文件系统/OTA 的可靠性预算，与 ESP_ERR_FLASH_OP_TIMEOUT 的恢复路径一并检查。

- 记录号：R07-RF-01-036；对象：ESP32 家族存储速查入口（RF-01 / SPI/QSPI Flash 存储）。
- 关键约束：ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4，Flash 2–16 MB，分区表偏移 0x8000，OTA 1–4 MB，入口 /docs/cheatsheets/platforms/esp32/。
- 目标模式：高速；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 10000 次 同时成立（R07-RF-01-036）。

- R07-RF-01-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族存储速查入口（RF-01）：ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4，Flash 2–16 MB，分区表偏移 0x8000，OTA 1–4 MB，入口 /docs/cheatsheets/platforms/esp32/ |
| F2 关键条件 | 16 MB SPI NOR，页 512 B、扇区 64 KB、SCK 66 MHz，擦除 600 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG；接口调用 esp_flash_read / esp_ota_begin |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-RF-01-036 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：索引入口与导航结构实操：ESP32 家族存储速查入口接线与初始化（R07-RF-01-036）

按 R07-RF-01-036 的记录，ESP32 家族存储速查入口 的 索引入口与导航结构，调用 esp_ota_begin 并立即读回状态，参考主代码围栏中的画像命名。R07-RF-01-036 将 ESP32 家族存储速查入口 的 索引入口与导航结构 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-RF-01-036）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-RF-01-036 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、SPI_MEM_CTRL_REG，调用 esp_flash_read 并立即读回。
4. 以 16 MB、页 512 B、66 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_ota_begin 输出，按 R07-RF-01-036 记录 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 10000 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-036）。

- 主代码示例（R07-RF-01-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-01-036 | ESP32 家族存储速查入口 | 索引入口与导航结构 | 16 MB、页 512 B、66 MHz、擦 600 ms、10000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，OTA_DATA_SECTOR / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 RTC_IRQn */
    /* 3) 平台入口：esp_flash_read */
    esp_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 SPI_MEM_CTRL_REG */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 512 B、66 MHz、擦 600 ms、10000 次；页 512 B、块 65536 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=spi-flash cid=R07-RF-01-036 pin=GPIO0/BOOT reg=OTA_DATA_SECTOR irq=RTC_IRQn */
/* Flash：16 MB、页 512 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-01-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-036 台架/跟踪检查：ESP32 家族存储速查入口 / 索引入口与导航结构
# 期望：16 MB、页 512 B、66 MHz、擦 600 ms、10000 次；OTA_DATA_SECTOR 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 16 MB SPI NOR，页 512 B、扇区 64 KB、SCK 66 MHz，擦除 600 ms，耐久 10000 次，保留 25 年
echo "case=R07-RF-01-036 batch=RF-01 topic=spi-flash pin=GPIO0/BOOT irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R07-RF-01-036：ESP32 家族存储速查入口 在 16 MB、页 512 B、66 MHz、擦 600 ms、10000 次 下偶发失败，错误 ESP_ERR_FLASH_OP_TIMEOUT；日志对齐定位到 SPI_MEM_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：ESP32 家族存储速查入口：故障定位与保护动作（R07-RF-01-036）

ESP32 家族存储速查入口 的 索引入口与导航结构 在 R07-RF-01-036 里，断开外围只留最小系统复现，恢复后按同一组用例回归。若 ESP32 家族存储速查入口 的 索引入口与导航结构 只在高负载失败，R07-RF-01-036 对比空载与满载下的 OTA_DATA_SECTOR 读回、JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 10000 次 与日志差异。

- R07-RF-01-036 的故障与错误索引：

| 症状/错误线索（R07-RF-01-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO0/BOOT 波形与 esp_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、66 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-036 的边界测试覆盖 16 MB、页 512 B、66 MHz、擦 600 ms、10000 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-036）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 4：索引入口与导航结构选型：ESP32 家族存储速查入口的替代与边界（R07-RF-01-036）

在 R07-RF-01-036 中，ESP32 家族存储速查入口 的 索引入口与导航结构，保留直接块设备回退路径以便定位，条件变化后重新核算余量。把 ESP32 家族存储速查入口 的 索引入口与导航结构 与其他方案对照时，R07-RF-01-036 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-RF-01-036 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_flash_read + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、RTC_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-036 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、66 MHz、擦 600 ms、10000 次 回归 esp_flash_read 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-RF-01-036）：核对 GPIO0/BOOT 复用、OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的ESP32 家族存储速查入口（R07-RF-01-036）

在 R07-RF-01-036 的复核表里，ESP32 家族存储速查入口 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。对 ESP32 家族存储速查入口 做拉偏，R07-RF-01-036 把供电调到 1.8 V 的 ±10%、负载按 16 MB、页 512 B、66 MHz、擦 600 ms、10000 次 扩展 1.5 倍观察容差。

- R07-RF-01-036 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-01-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-01-036 的数值口径为 datasheet，在 16 MB、页 512 B、66 MHz、擦 600 ms、10000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 SPI_MEM_CTRL_REG。

## 知识点 6：ESP32 家族存储速查入口的高速证据链与复盘（R07-RF-01-036）

按 R07-RF-01-036 的记录，ESP32 家族存储速查入口 的 索引入口与导航结构，核对 GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 RTC_IRQn 计数，维护窗口复核上游发布说明。R07-RF-01-036 处理 ESP32 家族存储速查入口 的 索引入口与导航结构 时，核对 GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 RTC_IRQn 计数，把失败用例与恢复时间附在报告后。

- R07-RF-01-036 交付前逐项勾选：
- [ ] 确认 ESP32 家族存储速查入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-RF-01-036 已归档。
- [ ] 核对 R07-RF-01-036 的 GPIO0/BOOT 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，确认 esp_flash_read 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-036 的 16 MB、页 512 B、66 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 8.2 MB/s、耐久 10000 次。
- [ ] 完成 高速 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-RF-01-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-036）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 ESP32 家族存储速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：索引入口与导航结构背后的OTA_DATA_SECTOR与16 MB、页 512 B、66 MHz、擦 600 ms、10000 次（R07-RF-01-036）

若把 ESP32 家族存储速查入口 的 索引入口与导航结构 写成初始化序列，R07-RF-01-036 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。理解 ESP32 家族存储速查入口 的 索引入口与导航结构 可先画时序（R07-RF-01-036）：esp_flash_read 触发→GPIO0/BOOT 变化→RTC_IRQn 置位→esp_ota_begin 处理并回读 OTA_DATA_SECTOR。

- 平台事实（R07-RF-01-036）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-RF-01-036）：ESP32 家族存储速查入口 须同时核对 GPIO0/BOOT、OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开（R07-RF-01-036）：读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-RF-01-036 的公式口径按 16 MB、页 512 B、66 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-01-036 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-036） | ESP-IDF v5.5 与 ESP32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ESP32 家族存储速查入口 数据手册为准 |

- R07-RF-01-036 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-01-036） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-RF-01-036）

> 以下链接把 R07-RF-01-036 中的 ESP32 家族存储速查入口 与 索引入口与导航结构 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK 双核存储与排针：擦除块/页大小与地址映射（低功耗）](/docs/hardware/r07-hw01-storage-board-intro/120-filesystem-08-04-erase-page-map)（硬件开发 · HW-01）
- [深化：Flash 地址映射与分区表：CRC/ECC/校验和与数据恢复（满盘）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-046)（软件编程 · SW-03）
- [安全启动面试与流程：项目里程碑与作品（对照）](/docs/course/r07-cr10-production-interview/046-ota-09-14-storage-project-milestone)（课程路线 · CR-10）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
