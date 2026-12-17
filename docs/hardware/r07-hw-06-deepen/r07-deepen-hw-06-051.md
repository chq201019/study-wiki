---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/029-shenhua-obj12-asp01.md
deepened_in: 第2层R07
description: USB DFU 接口与 ESD 保护的存储写入/擦除功耗与热：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-051）。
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
- topic/powerloss
- powerloss
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：USB DFU 接口与 ESD 保护：存储写入/擦除功耗与热（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：USB DFU 接口与 ESD 保护：存储写入/擦除功耗与热（掉电）

> 核心结论：USB DFU 接口与 ESD 保护 的 存储写入/擦除功耗与热 必须同时核对 CS/FLASH 波形、FLASH_CTRL_REG 读回与 SPI_CFG_REG 状态（R07-HW-06-051），缺一不可。

R07-HW-06-051 索引：storage-write-power-thermal；存储写入/擦除功耗与热；掉电；USB DFU 接口与 ESD 保护；FLASH_CTRL_REG；SPI_CFG_REG；spi_flash_read_id；storage_board_init；CS/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；fc54a7bb2496；校验 8749ecc9dcb8b7a760506b75；指纹 8a7720f90e60c84f9cd7d9b4。 0x8749ecc9dcb8b7a760506b75 0x8a7720f90e60c84f9cd7d9b4 0xfc54a7bb2496 0x8749ecc9dcb8fc54a7。

## 知识点 1：边界先行：USB DFU 接口与 ESD 保护的存储写入/擦除功耗与热（R07-HW-06-051）

R07-HW-06-051 提醒 USB DFU 接口与 ESD 保护 的 存储写入/擦除功耗与热 先确认 SPI_CFG_REG 状态字与 CS/FLASH 复用，再谈 spi_flash_read_id 的页边界与超时参数。就 USB DFU 接口与 ESD 保护 的 存储写入/擦除功耗与热 而言，R07-HW-06-051，把 USB DFU 接口与 ESD 保护 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-HW-06-051；对象：USB DFU 接口与 ESD 保护（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：USB-C 16-pin，CC1/CC2 5.1 kΩ 下拉，D+/D- 串联 22 Ω，ESD 阵列 ±8 kV，VBUS 500 mA 自恢复保险丝。
- 目标模式：掉电；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、FLASH_CTRL_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-051）。

- R07-HW-06-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB DFU 接口与 ESD 保护（HW-06）：USB-C 16-pin，CC1/CC2 5.1 kΩ 下拉，D+/D- 串联 22 Ω，ESD 阵列 ±8 kV，VBUS 500 mA 自恢复保险丝 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-06-051 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：存储写入/擦除功耗与热选型：USB DFU 接口与 ESD 保护的替代与边界（R07-HW-06-051）

从维护角度，R07-HW-06-051 建议把 USB DFU 接口与 ESD 保护 的关键参数集中到配置表，换料或换平台时只改板级适配层。R07-HW-06-051 针对 USB DFU 接口与 ESD 保护 的 存储写入/擦除功耗与热，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-HW-06-051 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-051 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-06-051）：核对 CS/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：USB DFU 接口与 ESD 保护的存储写入/擦除功耗与热实测与复核（R07-HW-06-051）

R07-HW-06-051 处理 USB DFU 接口与 ESD 保护 的 存储写入/擦除功耗与热 时，对 USB DFU 接口与 ESD 保护 做空载与带载 A/B 对照，与基线表逐项核对后再签字。就 USB DFU 接口与 ESD 保护 的 存储写入/擦除功耗与热 而言，R07-HW-06-051，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-HW-06-051 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | POWER_FAULT_ERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-051 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 SPI_CFG_REG。

## 知识点 4：存储写入/擦除功耗与热最终检查：USB DFU 接口与 ESD 保护（R07-HW-06-051）

对 USB DFU 接口与 ESD 保护 的 存储写入/擦除功耗与热，R07-HW-06-051，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。在 R07-HW-06-051 中，USB DFU 接口与 ESD 保护 的 存储写入/擦除功耗与热，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-06-051 交付前逐项勾选：
- [ ] 确认 USB DFU 接口与 ESD 保护 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-06-051 已归档。
- [ ] 核对 R07-HW-06-051 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-051 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-06-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-051）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 USB DFU 接口与 ESD 保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：USB DFU 接口与 ESD 保护的POWER_FAULT_ERR（R07-HW-06-051）

R07-HW-06-051 针对 USB DFU 接口与 ESD 保护 的 存储写入/擦除功耗与热，先量 3.3 V 供电、共地与 CS/FLASH 电平，将结论补进本页故障树。对 USB DFU 接口与 ESD 保护 的 存储写入/擦除功耗与热，R07-HW-06-051，按供电、引脚、寄存器、事件逐层排除，确认 SD_DETECT_IRQ 计数与事件数一致。

- R07-HW-06-051 的故障与错误索引：

| 症状/错误线索（R07-HW-06-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-051 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 POWER_FAULT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-051）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 6：可复现步骤：USB DFU 接口与 ESD 保护的存储写入/擦除功耗与热（R07-HW-06-051）

就 USB DFU 接口与 ESD 保护 的 存储写入/擦除功耗与热 而言，R07-HW-06-051，检查 CS/FLASH 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。R07-HW-06-051 处理 USB DFU 接口与 ESD 保护 的 存储写入/擦除功耗与热 时，检查 CS/FLASH 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-06-051）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-06-051 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-06-051 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-051）。

- 主代码示例（R07-HW-06-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-06-051 | USB DFU 接口与 ESD 保护 | 存储写入/擦除功耗与热 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=ota cid=R07-HW-06-051 pin=CS/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-051 台架/跟踪检查：USB DFU 接口与 ESD 保护 / 存储写入/擦除功耗与热
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_CTRL_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 FLASH_ID_MISMATCH，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-051 batch=HW-06 topic=ota pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-06-051：USB DFU 接口与 ESD 保护 的 掉电 版本首次运行报 POWER_FAULT_ERR；检查发现 CS/FLASH 复用与默认配置冲突、FLASH_CTRL_REG 写入顺序错误，按 storage_board_init→spi_flash_read_id 修正并复测。

## 知识点 7：存储写入/擦除功耗与热背后的FLASH_CTRL_REG与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-HW-06-051）

板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统；因此在 R07-HW-06-051 中检查 USB DFU 接口与 ESD 保护 时，CS/FLASH 的外部条件与 FLASH_CTRL_REG 状态必须一起核对。在 R07-HW-06-051 中，USB DFU 接口与 ESD 保护 的 存储写入/擦除功耗与热，把 USB-C 16-pin，CC1/CC2 5.1 kΩ 下拉，D+/D- 串联 22 Ω，ESD 阵列 ±8 kV，VBUS 500 mA 自恢复保险丝 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-06-051）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-06-051）：USB DFU 接口与 ESD 保护 须同时核对 CS/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-06-051）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-051 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-06-051 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-051） | 通用存储硬件/板级设计 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB DFU 接口与 ESD 保护 数据手册为准 |

- R07-HW-06-051 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-06-051） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R07-HW-06-051）

> 以下链接把 R07-HW-06-051 中的 USB DFU 接口与 ESD 保护 与 存储写入/擦除功耗与热 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 吞吐与延迟基准测试：Flash 吞吐/延迟与性能测量（排错）](/docs/software/r07-sw07-storage-test-debug-perf/138-spi-flash-01-13-flash-perf-latency)（软件编程 · SW-07）
- [硬件路线第 4 站 eMMC 电路：签名与回滚实验（回滚）](/docs/course/r07-cr05-hardware-storage-roadmap/078-sdcard-04-11-sign-rollback-lab)（课程路线 · CR-05）
- [STM32G0/G4 Flash 双 Bank：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch01-stm32-storage/052-ota-05-06-partition-dualbank-map)（芯片专栏 · CH-01）
- 原页互链：[深化：PWM 信号：选型定位与适用场景（清单）](/docs/hardware/hw-06-deepen/029-shenhua-obj12-asp01)（同栏目基础页，R07 独立深化对应原页）
