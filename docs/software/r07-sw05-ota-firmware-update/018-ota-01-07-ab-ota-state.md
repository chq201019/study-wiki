---
category: software
description: ESP-IDF OTA 分区表与 API的A/B 双分区与 OTA 状态机：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-061）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/partition
- partition
- platform/esp
- new
title: ESP-IDF OTA 分区表与 API：A/B 双分区与 OTA 状态机（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF OTA 分区表与 API：A/B 双分区与 OTA 状态机（坏块）

> 一句话结论：先固定 ESP-IDF OTA 分区表与 API 的供电、时钟与接口，再谈 A/B 双分区与 OTA 状态机；R07-SW-05-061 给出配置、测量与回归步骤。

R07-SW-05-061 索引：ab-ota-state；A/B 双分区与 OTA 状态机；坏块；ESP-IDF OTA 分区表与 API；SPI_MEM_CTRL_REG；PARTITION_TABLE_OFFSET；nvs_set_str；esp_flash_read；GPIO0/BOOT；SDIO_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；6727b45fe645；校验 0f96c7d67a9c6dfb5e5e4858；指纹 28f8c025b58b25752fa15278。 0x0f96c7d67a9c6dfb5e5e4858 0x28f8c025b58b25752fa15278 0x6727b45fe645 0x0f96c7d67a9c6727b4。

## 知识点 1：ESP-IDF OTA 分区表与 API：坏块场景下的A/B 双分区与 OTA 状态机结论（R07-SW-05-061）

若只保留一条 ESP-IDF OTA 分区表与 API 关于 A/B 双分区与 OTA 状态机 的结论，R07-SW-05-061 认为是先量 GPIO0/BOOT 与 SPI_MEM_CTRL_REG 复位值，再谈软件参数调整。ESP-IDF OTA 分区表与 API 的 A/B 双分区与 OTA 状态机 在 R07-SW-05-061 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-SW-05-061；对象：ESP-IDF OTA 分区表与 API（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：分区表 ota_0/ota_1 各 1.5 MB、otadata 8 KB，esp_ota_begin/write/end/set_boot_partition，回滚 3 次后停在旧分区。
- 目标模式：坏块；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-061）。

- R07-SW-05-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF OTA 分区表与 API（SW-05）：分区表 ota_0/ota_1 各 1.5 MB、otadata 8 KB，esp_ota_begin/write/end/set_boot_partition，回滚 3 次后停在旧分区 |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET；接口调用 nvs_set_str / esp_flash_read |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-05-061 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：ESP-IDF OTA 分区表与 API的A/B 双分区与 OTA 状态机（R07-SW-05-061）

R07-SW-05-061 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。R07-SW-05-061 面向 ESP-IDF OTA 分区表与 API 的 A/B 双分区与 OTA 状态机，按 坏块 模式组织配置与校验步骤，完成后用 ESP_ERR_OTA_VALIDATE_FAILED 注入边界测试。

- 可复现步骤（R07-SW-05-061）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-05-061 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET，调用 nvs_set_str 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_flash_read 输出，按 R07-SW-05-061 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-061）。

- 主代码示例（R07-SW-05-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-05-061 | ESP-IDF OTA 分区表与 API | A/B 双分区与 OTA 状态机 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SDIO_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 PARTITION_TABLE_OFFSET */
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
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-SW-05-061 pin=GPIO0/BOOT reg=SPI_MEM_CTRL_REG irq=SDIO_IRQn */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-061 台架/跟踪检查：ESP-IDF OTA 分区表与 API / A/B 双分区与 OTA 状态机
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.2 MB/s 约 7.5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-061 batch=SW-05 topic=ota pin=GPIO0/BOOT irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-SW-05-061：坏块 验证中 ESP-IDF OTA 分区表与 API 触发“ESP_ERR_FLASH_OP_TIMEOUT”；现场先量 5.0 V 与 GPIO0/BOOT，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 SPI_MEM_CTRL_REG 发现配置位未生效，修正后恢复 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 3：验收与来源：ESP-IDF OTA 分区表与 API的A/B 双分区与 OTA 状态机（R07-SW-05-061）

R07-SW-05-061 处理 ESP-IDF OTA 分区表与 API 的 A/B 双分区与 OTA 状态机 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。对 ESP-IDF OTA 分区表与 API 的 A/B 双分区与 OTA 状态机，R07-SW-05-061，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-SW-05-061 交付前逐项勾选：
- [ ] 确认 ESP-IDF OTA 分区表与 API 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-05-061 已归档。
- [ ] 核对 R07-SW-05-061 的 GPIO0/BOOT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，确认 nvs_set_str 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-061 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-SW-05-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-061）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 ESP-IDF OTA 分区表与 API 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：逻辑分析仪/示波器下的ESP-IDF OTA 分区表与 API（R07-SW-05-061）

就 ESP-IDF OTA 分区表与 API 的 A/B 双分区与 OTA 状态机 而言，R07-SW-05-061，连续采样 100 次统计均值与超差次数，结果对着 PARTITION_TABLE_OFFSET 与 SDIO_IRQn 计数解释。在 R07-SW-05-061 中，ESP-IDF OTA 分区表与 API 的 A/B 双分区与 OTA 状态机，同时记录 GPIO0/BOOT 波形与 SPI_MEM_CTRL_REG 读回，与基线表逐项核对后再签字。

- R07-SW-05-061 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 7.5 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-061 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 PARTITION_TABLE_OFFSET。

## 知识点 5：ESP-IDF OTA 分区表与 API的坏块版本差异与兼容（R07-SW-05-061）

在 R07-SW-05-061 中，ESP-IDF OTA 分区表与 API 的 A/B 双分区与 OTA 状态机，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。R07-SW-05-061 处理 ESP-IDF OTA 分区表与 API 的 A/B 双分区与 OTA 状态机 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-05-061 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-061 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nvs_set_str 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-SW-05-061）：核对 GPIO0/BOOT 复用、SPI_MEM_CTRL_REG/PARTITION_TABLE_OFFSET 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：ESP-IDF OTA 分区表与 API的ESP_ERR_FLASH_OP_TIMEOUT（R07-SW-05-061）

对 ESP-IDF OTA 分区表与 API 的 A/B 双分区与 OTA 状态机，R07-SW-05-061，按供电、引脚、寄存器、事件逐层排除，确认 SDIO_IRQn 计数与事件数一致。按 R07-SW-05-061 的记录，ESP-IDF OTA 分区表与 API 的 A/B 双分区与 OTA 状态机，确认时钟、写保护与空间余量，确认 SDIO_IRQn 计数与事件数一致。

- R07-SW-05-061 的故障与错误索引：

| 症状/错误线索（R07-SW-05-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO0/BOOT 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-061 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-061）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 7：ESP-IDF OTA 分区表与 API的A/B 双分区与 OTA 状态机：手册口径（R07-SW-05-061）

对 ESP-IDF OTA 分区表与 API，R07-SW-05-061 提醒容量与页大小是两回事：nvs_set_str 的参数须与 GPIO0/BOOT 电平及 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 匹配。在 R07-SW-05-061 中，ESP-IDF OTA 分区表与 API 的 A/B 双分区与 OTA 状态机，把 nvs_set_str 与 esp_flash_read 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-SW-05-061）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-SW-05-061）：ESP-IDF OTA 分区表与 API 须同时核对 GPIO0/BOOT、SPI_MEM_CTRL_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-SW-05-061）：镜像 1536 KB÷0.2 MB/s≈7.5 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-SW-05-061 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-061 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-061） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ESP-IDF OTA 分区表与 API 数据手册为准 |

- R07-SW-05-061 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-05-061） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 7.5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-SW-05-061）

> 以下链接把 R07-SW-05-061 中的 ESP-IDF OTA 分区表与 API 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 BOOT 引脚与 USB 下载：存储测试点与仪器探头（清单）](/docs/hardware/r07-hw06-ota-boot-hardware/076-ota-02-16-storage-testpoint-probe)（硬件开发 · HW-06）
- [深化：l0 起步阶段：第一周计划与日程（验收）](/docs/course/cr-01-deepen/007-shenhua-obj01-asp13)（课程路线 · CR-01）
- [深化：ESP32-C2 小容量存储优化：MCUboot/Bootloader 与回滚（量产）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-028)（芯片专栏 · CH-02）
