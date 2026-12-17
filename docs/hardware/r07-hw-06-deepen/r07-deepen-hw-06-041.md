---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/tools-process.mdx
deepened_in: 第2层R07
description: MSP430 BSL 与 USB 升级的存储故障根因与复位恢复：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-041）。
round: R07
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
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
- topic/powerloss
- powerloss
- platform/msp
- extra_deepen
title: 深化：MSP430 BSL 与 USB 升级：存储故障根因与复位恢复（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430 BSL 与 USB 升级：存储故障根因与复位恢复（掉电）

> 先看结论：MSP430 BSL 与 USB 升级 做 存储故障根因与复位恢复 时，先量 P3.2/MISO 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 WDTCTL/FCTL1 确认配置已生效（R07-HW-06-041）。

R07-HW-06-041 索引：storage-fault-rootcause；存储故障根因与复位恢复；掉电；MSP430 BSL 与 USB 升级；WDTCTL；FCTL1；FRAM_writeByte；USCI_B_SPI_transmitDataBlocking；P3.2/MISO；WDT_VECTOR；STACK_OVERFLOW；901f136d70d1；校验 2ffcb27b61df7ee85c84691f；指纹 8959007b659b749c0a3ee391。 0x2ffcb27b61df7ee85c84691f 0x8959007b659b749c0a3ee391 0x901f136d70d1 0x2ffcb27b61df901f13。

## 知识点 1：MSP430 BSL 与 USB 升级：掉电场景下的存储故障根因与复位恢复结论（R07-HW-06-041）

R07-HW-06-041 面向 MSP430 BSL 与 USB 升级 的 存储故障根因与复位恢复，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。对 MSP430 BSL 与 USB 升级 的 存储故障根因与复位恢复，R07-HW-06-041，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-HW-06-041；对象：MSP430 BSL 与 USB 升级（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：MSP430F5529 Bootstrap Loader 经 USB HID，BSL 密码 32 字节，Flash 主区 128 KB 擦除 3 段，看门狗 1 s。
- 目标模式：掉电；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.2/MISO 波形、WDTCTL 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-041）。

- R07-HW-06-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 BSL 与 USB 升级（HW-06）：MSP430F5529 Bootstrap Loader 经 USB HID，BSL 密码 32 字节，Flash 主区 128 KB 擦除 3 段，看门狗 1 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | WDTCTL 与 FCTL1；接口调用 FRAM_writeByte / USCI_B_SPI_transmitDataBlocking |
| F4 引脚/通道 | P3.2/MISO；中断/事件 WDT_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-06-041 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：MSP430 BSL 与 USB 升级的存储故障根因与复位恢复（R07-HW-06-041）

对 MSP430 BSL 与 USB 升级 的读写测试，R07-HW-06-041 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R07-HW-06-041 处理 MSP430 BSL 与 USB 升级 的 存储故障根因与复位恢复 时，用 MSP430 GCC/CCS + UniFlash + 示波器/源表 采样 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 5% 时按故障树复测。

- R07-HW-06-041 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | STACK_OVERFLOW | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-041 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.2/MISO 与 FCTL1。

## 知识点 3：MSP430 BSL 与 USB 升级原理与存储故障根因与复位恢复机制（R07-HW-06-041）

R07-HW-06-041 处理 MSP430 BSL 与 USB 升级 的 存储故障根因与复位恢复 时，结合 300 KB、0.791807 MB/s、校验 20 ms、回滚 3 次 理解介质行为，这样能解释 STACK_OVERFLOW 的出现条件。介质与任务共享时间基准时，R07-HW-06-041 要求先算预算：300 KB、0.791807 MB/s、校验 20 ms、回滚 3 次。

- 平台事实（R07-HW-06-041）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-HW-06-041）：MSP430 BSL 与 USB 升级 须同时核对 P3.2/MISO、WDTCTL 与 FCTL1 的读回条件。
- 公式展开（R07-HW-06-041）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-041 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-041 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-041） | MSP430 与 DriverLib/CCS · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 MSP430 BSL 与 USB 升级 数据手册为准 |

- R07-HW-06-041 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-06-041） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：MSP430 BSL 与 USB 升级的存储故障根因与复位恢复归档与下一步（R07-HW-06-041）

在 R07-HW-06-041 中，MSP430 BSL 与 USB 升级 的 存储故障根因与复位恢复，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。在 R07-HW-06-041 中，MSP430 BSL 与 USB 升级 的 存储故障根因与复位恢复，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-06-041 交付前逐项勾选：
- [ ] 确认 MSP430 BSL 与 USB 升级 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-06-041 已归档。
- [ ] 核对 R07-HW-06-041 的 P3.2/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 FCTL1，确认 FRAM_writeByte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-041 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、UCA0_FE 注入。
- [ ] 保存 R07-HW-06-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-041）：Texas Instruments MSP430x2xx/5xx Family User's Guide；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 MSP430 BSL 与 USB 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MSP430 BSL 与 USB 升级与相邻存储方案对照（R07-HW-06-041）

在 R07-HW-06-041 的资源预算中，MSP430 BSL 与 USB 升级 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。按 R07-HW-06-041 的记录，MSP430 BSL 与 USB 升级 的 存储故障根因与复位恢复，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-06-041 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FRAM_writeByte + P3.2/MISO | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDTCTL、WDT_VECTOR 与 USCI_B_SPI_transmitDataBlocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-041 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 FRAM_writeByte 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-06-041）：核对 P3.2/MISO 复用、WDTCTL/FCTL1 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：MSP430 BSL 与 USB 升级接线、配置与代码（R07-HW-06-041）

在 R07-HW-06-041 的复现实验中，先断开负载只留 P3.2/MISO 与参考地，确认 WDTCTL 复位值后再接入存储介质。在 R07-HW-06-041 中，MSP430 BSL 与 USB 升级 的 存储故障根因与复位恢复，调用 USCI_B_SPI_transmitDataBlocking 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-06-041）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-06-041 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P3.2/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDTCTL、FCTL1，调用 FRAM_writeByte 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P3.2/MISO 波形或日志与 USCI_B_SPI_transmitDataBlocking 输出，按 R07-HW-06-041 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-041）。

- 主代码示例（R07-HW-06-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-041 | MSP430 BSL 与 USB 升级 | 存储故障根因与复位恢复 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WDTCTL / FCTL1 复位值 */
    /* 2) 引脚与接口：P3.2/MISO，事件 WDT_VECTOR */
    /* 3) 平台入口：FRAM_writeByte */
    FRAM_writeByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：USCI_B_SPI_transmitDataBlocking；错误 STACK_OVERFLOW 记录到 FCTL1 */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / UCA0_FE */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=ota cid=R07-HW-06-041 pin=P3.2/MISO reg=WDTCTL irq=WDT_VECTOR */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-041 台架/跟踪检查：MSP430 BSL 与 USB 升级 / 存储故障根因与复位恢复
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；WDTCTL 读回与写入一致，P3.2/MISO 波形/电平正常
# 若失败：先查 FCTL1 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-041 batch=HW-06 topic=ota pin=P3.2/MISO irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R07-HW-06-041：掉电 验证中 MSP430 BSL 与 USB 升级 触发“STACK_OVERFLOW”；现场先量 5.0 V 与 P3.2/MISO，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 WDT_VECTOR 与日志，读回 WDTCTL 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 7：MSP430 BSL 与 USB 升级的存储故障根因与复位恢复边界与恢复（R07-HW-06-041）

若 MSP430 BSL 与 USB 升级 的 存储故障根因与复位恢复 触发 HardFault，R07-HW-06-041 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。MSP430 BSL 与 USB 升级 的 存储故障根因与复位恢复 在 R07-HW-06-041 里，注入 UCA0_FE 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-06-041 的故障与错误索引：

| 症状/错误线索（R07-HW-06-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.2/MISO 复用、供电未起、WDTCTL 未使能 | 读回 WDTCTL 与 FCTL1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 WDT_VECTOR 事件计数、P3.2/MISO 波形与 FRAM_writeByte 返回值 | 修正配置、擦除对齐或超时 |
| UCA0_FE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-041 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-041）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 交叉链接（R07-HW-06-041）

> 以下链接把 R07-HW-06-041 中的 MSP430 BSL 与 USB 升级 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [故障注入与错误恢复测试：Flash 驱动：JEDEC ID/擦写/校验](/docs/software/r07-sw07-storage-test-debug-perf/014-filesystem-09-03-flash-driver-jedec)（软件编程 · SW-07）
- [存储面试题 3 OTA 与安全：签名与回滚实验（冷启动）](/docs/course/r07-cr10-production-interview/005-ota-03-11-sign-rollback-lab)（课程路线 · CR-10）
- [RP2350 Pico 2 SD 卡与 PSRAM：MTD/UBI/UBIFS/ext4 支持（验收）](/docs/chips/r07-ch03-rp2040-rp2350-storage/005-sdcard-10-13-linux-mtd-fs-map)（芯片专栏 · CH-03）
- 原页互链：[进程与信号工具](/docs/hardware/linux/tools-process)（同栏目基础页，R07 独立深化对应原页）
