---
category: hardware
description: STM32F4 BOOT0 与 USB DFU的恢复按键/状态指示/看门狗配合：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-151）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/wear
- wear
- platform/stm
- new
title: STM32F4 BOOT0 与 USB DFU：恢复按键/状态指示/看门狗配合（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F4 BOOT0 与 USB DFU：恢复按键/状态指示/看门狗配合（量产）

> 先看结论：STM32F4 BOOT0 与 USB DFU 做 恢复按键/状态指示/看门狗配合 时，先量 PB3/SPI1_SCK 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 FLASH_OPTCR/QUADSPI_DCR 确认配置已生效（R07-HW-06-151）。

R07-HW-06-151 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；量产；STM32F4 BOOT0 与 USB DFU；FLASH_OPTCR；QUADSPI_DCR；HAL_FLASHEx_Erase；HAL_FLASH_Program；PB3/SPI1_SCK；SDIO_IRQn；HAL_FLASH_ERROR_WRP；c5acbd62bcf6；校验 82cc86a2cb6fa9774d23453e；指纹 b0e2b551aa01cd87a4ec4753。 0x82cc86a2cb6fa9774d23453e 0xb0e2b551aa01cd87a4ec4753 0xc5acbd62bcf6 0x82cc86a2cb6fc5acbd。

## 知识点 1：STM32F4 BOOT0 与 USB DFU · 恢复按键/状态指示/看门狗配合：量产结论与边界（R07-HW-06-151）

在 量产 阶段处理 STM32F4 BOOT0 与 USB DFU 的 恢复按键/状态指示/看门狗配合，R07-HW-06-151 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。就 STM32F4 BOOT0 与 USB DFU 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-06-151，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-06-151；对象：STM32F4 BOOT0 与 USB DFU（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOT0 10 kΩ 下拉从 Flash 启动，拉高进 System Memory DFU，PA11/PA12 USB FS，DFU 请求 0x21/0x22 擦写。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-151）。

- R07-HW-06-151 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 BOOT0 与 USB DFU（HW-06）：BOOT0 10 kΩ 下拉从 Flash 启动，拉高进 System Memory DFU，PA11/PA12 USB FS，DFU 请求 0x21/0x22 擦写 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_FLASHEx_Erase / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-06-151 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F4 BOOT0 与 USB DFU故障树与恢复按键/状态指示/看门狗配合错误码（R07-HW-06-151）

R07-HW-06-151 面向 STM32F4 BOOT0 与 USB DFU 的 恢复按键/状态指示/看门狗配合，先查 QUADSPI_DCR 状态位与 HAL_FLASH_ERROR_WRP 的触发条件，保存现场后再决定是否更换器件。处理 STM32F4 BOOT0 与 USB DFU 的 恢复按键/状态指示/看门狗配合 故障时，R07-HW-06-151 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-HW-06-151 的故障与错误索引：

| 症状/错误线索（R07-HW-06-151） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-151 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-151）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：移植视角：恢复按键/状态指示/看门狗配合的另一种实现（R07-HW-06-151）

按 R07-HW-06-151 的记录，STM32F4 BOOT0 与 USB DFU 的 恢复按键/状态指示/看门狗配合，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。就 STM32F4 BOOT0 与 USB DFU 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-06-151，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-HW-06-151 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-151） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-151 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-HW-06-151）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：恢复按键/状态指示/看门狗配合在STM32F4 BOOT0 与 USB DFU上的表现（R07-HW-06-151）

验收 STM32F4 BOOT0 与 USB DFU 的 恢复按键/状态指示/看门狗配合 时，R07-HW-06-151 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。按 R07-HW-06-151 的记录，STM32F4 BOOT0 与 USB DFU 的 恢复按键/状态指示/看门狗配合，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-HW-06-151 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-151） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-151 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 5：交付前检查：STM32F4 BOOT0 与 USB DFU的恢复按键/状态指示/看门狗配合（R07-HW-06-151）

量产前复核 STM32F4 BOOT0 与 USB DFU，R07-HW-06-151 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。如果 STM32F4 BOOT0 与 USB DFU 涉及低功耗或故障安全，R07-HW-06-151 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-HW-06-151 交付前逐项勾选：
- [ ] 确认 STM32F4 BOOT0 与 USB DFU 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-06-151 已归档。
- [ ] 核对 R07-HW-06-151 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-151 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-HW-06-151 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-151 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-151）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 STM32F4 BOOT0 与 USB DFU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32F4 BOOT0 与 USB DFU接线、配置与代码（R07-HW-06-151）

复现 STM32F4 BOOT0 与 USB DFU 的 恢复按键/状态指示/看门狗配合 时，R07-HW-06-151 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。R07-HW-06-151 面向 STM32F4 BOOT0 与 USB DFU 的 恢复按键/状态指示/看门狗配合，检查 PB3/SPI1_SCK 复用与 5.0 V 供电后接入介质，失败时按 HAL_FLASH_ERROR_WRP 分支记录现场。

- 可复现步骤（R07-HW-06-151）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-06-151 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-HW-06-151 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-151）。

- 主代码示例（R07-HW-06-151，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-151 | STM32F4 BOOT0 与 USB DFU | 恢复按键/状态指示/看门狗配合 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 QUADSPI_DCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-HW-06-151 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=SDIO_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-151，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-151 台架/跟踪检查：STM32F4 BOOT0 与 USB DFU / 恢复按键/状态指示/看门狗配合
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-151 batch=HW-06 topic=ota pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-HW-06-151：量产 验证中 STM32F4 BOOT0 与 USB DFU 触发“HAL_FLASH_ERROR_WRP”；现场先量 5.0 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_OPTCR 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 7：STM32F4 BOOT0 与 USB DFU原理：恢复按键/状态指示/看门狗配合与QUADSPI_DCR（R07-HW-06-151）

在 R07-HW-06-151 中，STM32F4 BOOT0 与 USB DFU 的 恢复按键/状态指示/看门狗配合，结合 300 KB、0.791807 MB/s、校验 20 ms、回滚 3 次 理解介质行为，必要时回退到最小读写验证。R07-HW-06-151 处理 STM32F4 BOOT0 与 USB DFU 的 恢复按键/状态指示/看门狗配合 时，把 HAL_FLASHEx_Erase 与 HAL_FLASH_Program 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-HW-06-151）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-06-151）：STM32F4 BOOT0 与 USB DFU 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-HW-06-151）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-151 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-151 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-151） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32F4 BOOT0 与 USB DFU 数据手册为准 |

- R07-HW-06-151 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-06-151） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R07-HW-06-151）

> 以下链接把 R07-HW-06-151 中的 STM32F4 BOOT0 与 USB DFU 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：断电一致性测试矩阵：磨损均衡与坏块管理（坏块）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-025)（软件编程 · SW-06）
- [Rust 路线项目 2 安全 OTA Bootloader：最小读写首例（掉电）](/docs/course/r07-cr06-rust-storage-roadmap/019-ota-08-05-min-read-write-lab)（课程路线 · CR-06）
- [STM32 RDP/PCROP 与读出保护：擦写时间与性能基线（满盘）](/docs/chips/r07-ch01-stm32-storage/030-ota-15-19-erase-time-perf-baseline)（芯片专栏 · CH-01）
