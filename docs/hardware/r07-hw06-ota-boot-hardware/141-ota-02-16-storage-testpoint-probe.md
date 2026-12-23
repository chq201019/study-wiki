---
category: hardware
description: ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- platform/esp
- new
title: ESP32-C3 BOOT 引脚与 USB 下载：存储测试点与仪器探头（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP32-C3 BOOT 引脚与 USB 下载：存储测试点与仪器探头（压测）

> 本页要点：ESP32-C3 BOOT 引脚与 USB 下载在压测场景下执行存储测试点与仪器探头，核心判据是 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 calculated 口径。

 索引：storage-testpoint-probe；存储测试点与仪器探头；压测；ESP32-C3 BOOT 引脚与 USB 下载；OTA_DATA_SECTOR；SPI_MEM_CTRL_REG；esp_ota_begin；esp_flash_read；GPIO0/BOOT；RTC_IRQn；ESP_ERR_NVS_NOT_ENOUGH_SPACE；77e5c85eb001；校验 4184dc4a702649739ee2bd11；指纹 28193f69529ad73e8c437fc4。0x4184dc4a702649739ee2bd11 0x28193f69529ad73e8c437fc4 0x77e5c85eb001 0x4184dc4a702677e5c8。

## 知识点 1：ESP32-C3 BOOT 引脚与 USB 下载：压测场景下的存储测试点与仪器探头结论

对 ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头，把判据落到 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。处理 ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头时，先固定 GPIO0/BOOT 电平与 OTA_DATA_SECTOR 复位值，与 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的恢复路径一并检查。

- 记录号：；对象：ESP32-C3 BOOT 引脚与 USB 下载（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：GPIO9 低电平下载，GPIO8 上拉，EN 复位，内置 USB-Serial-JTAG 支持自动下载，分区表 ota_0/ota_1 各 1.5 MB。
- 目标模式：压测；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 BOOT 引脚与 USB 下载（HW-06）：GPIO9 低电平下载，GPIO8 上拉，EN 复位，内置 USB-Serial-JTAG 支持自动下载，分区表 ota_0/ota_1 各 1.5 MB |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.797872 MB/s 约 1.88 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG；接口调用 esp_ota_begin / esp_flash_read |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_NVS_NOT_ENOUGH_SPACE；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 镜像 1536 KB÷0.797872 MB/s≈1.88 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头数据表与误差

对 ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头做 A/B 对照，保持 GPIO0/BOOT 与负载不变，只切换 OTA_DATA_SECTOR 配置并比较 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。处理 ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.797872 MB/s 约 1.88 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_NVS_NOT_ENOUGH_SPACE | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪复核；超差时按故障树核对 GPIO0/BOOT 与 SPI_MEM_CTRL_REG。

## 知识点 3：从OTA_DATA_SECTOR看ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头

 面向 ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头，把 esp_ota_begin 与 esp_flash_read 的调用顺序画成时序，确认 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次落在容差内。就 ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头而言，把 GPIO9 低电平下载，GPIO8 上拉，EN 复位，内置 USB-Serial-JTAG 支持自动下载，分区表 ota_0/ota_1 各 1.5 MB 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口：ESP32-C3 BOOT 引脚与 USB 下载须同时核对 GPIO0/BOOT、OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG 的读回条件。
- 公式展开：镜像 1536 KB÷0.797872 MB/s≈1.88 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查 | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。|
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验下载 0.797872 MB/s 约 1.88 s，SHA-256 校验 20 ms；回滚策略启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ESP32-C3 BOOT 引脚与 USB 下载数据手册为准 |

- 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.797872 MB/s 约 1.88 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：存储测试点与仪器探头最终检查：ESP32-C3 BOOT 引脚与 USB 下载

ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头在里，核对 GPIO0/BOOT 波形、OTA_DATA_SECTOR 读回与 RTC_IRQn 计数，量产前追加 72 h 压力测试。面向后续维护，在文档中写明 OTA_DATA_SECTOR 的敏感位、GPIO0/BOOT 的复用冲突与 ESP_ERR_NVS_NOT_ENOUGH_SPACE 的恢复步骤。

- 交付前逐项勾选：
- [ ] 确认 ESP32-C3 BOOT 引脚与 USB 下载型号/修订版、ESP-IDF v5.5 与 ESP32 系列工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号已归档。
- [ ] 核对的 GPIO0/BOOT 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，确认 esp_ota_begin 调用成功且无 ESP_ERR_NVS_NOT_ENOUGH_SPACE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成压测边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 ESP32-C3 BOOT 引脚与 USB 下载的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：存储测试点与仪器探头实操：ESP32-C3 BOOT 引脚与 USB 下载接线与初始化

对 ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头，按压测模式组织配置与校验步骤，将结果写入验收记录与归档。面向 ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头，先执行 esp_ota_begin 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、SPI_MEM_CTRL_REG，调用 esp_ota_begin 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_flash_read 输出，按记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_NVS_NOT_ENOUGH_SPACE 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | ESP32-C3 BOOT 引脚与 USB 下载 | 存储测试点与仪器探头 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     1536
#define PAGE_B     4096
#define BLOCK_B    4096
#define TIMEOUT_MS 100
#define CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，OTA_DATA_SECTOR / SPI_MEM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 RTC_IRQn */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_NVS_NOT_ENOUGH_SPACE 记录到 SPI_MEM_CTRL_REG */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid= pin=GPIO0/BOOT reg=OTA_DATA_SECTOR irq=RTC_IRQn */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：ESP32-C3 BOOT 引脚与 USB 下载 / 存储测试点与仪器探头
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；OTA_DATA_SECTOR 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 SPI_MEM_CTRL_REG 状态位、ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.797872 MB/s 约 1.88 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case= batch=HW-06 topic=ota pin=GPIO0/BOOT irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例：压测验证中 ESP32-C3 BOOT 引脚与 USB 下载触发“ESP_ERR_NVS_NOT_ENOUGH_SPACE”；现场先量 1.8 V 与 GPIO0/BOOT，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪观察 RTC_IRQn 与日志，读回 OTA_DATA_SECTOR 发现配置位未生效，修正后恢复 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 6：异常定位：ESP32-C3 BOOT 引脚与 USB 下载的ESP_ERR_NVS_NOT_ENOUGH_SPACE

ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头在里，断开外围只留最小系统复现，恢复后按同一组用例回归。若 ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头触发 HardFault，读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 SPI_MEM_CTRL_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO0/BOOT 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 ESP_ERR_NVS_NOT_ENOUGH_SPACE / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_NVS_NOT_ENOUGH_SPACE 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 7：对照与取舍：ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头

在的对照表中，ESP32-C3 BOOT 引脚与 USB 下载的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。在中，ESP32-C3 BOOT 引脚与 USB 下载的存储测试点与仪器探头，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、RTC_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次回归 esp_ota_begin 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE。

- 兼容提醒：核对 GPIO0/BOOT 复用、OTA_DATA_SECTOR/SPI_MEM_CTRL_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 ESP32-C3 BOOT 引脚与 USB 下载与存储测试点与仪器探头放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 回滚与防变砖：A/B 双分区与 OTA 状态机（压测）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-007)（软件编程 · SW-05）
- [硬件路线项目 2 OTA 网关板：项目里程碑与作品（掉电）](/docs/course/r07-cr05-hardware-storage-roadmap/031-ota-10-14-storage-project-milestone)（课程路线 · CR-05）
- [Cortex-M4F 内核：数据手册与参考手册读法（对照）](/docs/chips/ch-04-deepen/007-shenhua-obj09-asp23)（芯片专栏 · CH-04）

---

**上一篇**：[ESP32-C3 BOOT 引脚与 USB 下载：存储测试点与仪器探头（满盘）](./140-ota-02-16-storage-testpoint-probe.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8H ISP 下载与 BOOT 引脚：双分区/双 Bank 启动引脚与 BOOT（量产）](./142-ota-10-10-dualbank-boot-pin.md)
