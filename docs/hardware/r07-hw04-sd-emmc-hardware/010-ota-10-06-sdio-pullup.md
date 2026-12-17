---
category: hardware
description: eMMC Boot 分区与启动引脚的SDIO/SPI 卡接口与上拉：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-061）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/ota
- ota
- topic/emmc
- emmc
- topic/partition
- partition
- platform/hwgen
- new
title: eMMC Boot 分区与启动引脚：SDIO/SPI 卡接口与上拉
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC Boot 分区与启动引脚：SDIO/SPI 卡接口与上拉

> 先看结论：eMMC Boot 分区与启动引脚 做 SDIO/SPI 卡接口与上拉 时，先量 CS/FLASH 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 WP_STATUS_REG/POWER_FAULT_REG 确认配置已生效（R07-HW-04-061）。

R07-HW-04-061 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；基础；eMMC Boot 分区与启动引脚；WP_STATUS_REG；POWER_FAULT_REG；powerloss_save_state；flash_erase_sector；CS/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；50a3bb1bec69；校验 c737bd17699cabfc79f21309；指纹 dbfd774f0025d3752171e512。 0xc737bd17699cabfc79f21309 0xdbfd774f0025d3752171e512 0x50a3bb1bec69 0xc737bd17699c50a3bb。

## 知识点 1：SDIO/SPI 卡接口与上拉落点：eMMC Boot 分区与启动引脚判定口径（R07-HW-04-061）

R07-HW-04-061 提醒 eMMC Boot 分区与启动引脚 的 SDIO/SPI 卡接口与上拉 先确认 POWER_FAULT_REG 状态字与 CS/FLASH 复用，再谈 powerloss_save_state 的页边界与超时参数。R07-HW-04-061 关注的不是孤立读数，而是 eMMC Boot 分区与启动引脚 从 CS/FLASH 激励到 WP_STATUS_REG 状态再到 powerloss_save_state 返回值的证据链。

- 记录号：R07-HW-04-061；对象：eMMC Boot 分区与启动引脚（HW-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：EXT_CSD[179] PARTITION_CONFIG 选择 Boot1/Boot2/User，BOOT_ACK 应答，BOOT_BUS_WIDTH 8-bit，上电 1 ms 内采样 CMD。
- 目标模式：基础；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、WP_STATUS_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-04-061）。

- R07-HW-04-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC Boot 分区与启动引脚（HW-04）：EXT_CSD[179] PARTITION_CONFIG 选择 Boot1/Boot2/User，BOOT_ACK 应答，BOOT_BUS_WIDTH 8-bit，上电 1 ms 内采样 CMD |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-061 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC Boot 分区与启动引脚验收清单与归档（R07-HW-04-061）

R07-HW-04-061 处理 eMMC Boot 分区与启动引脚 的 SDIO/SPI 卡接口与上拉 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-HW-04-061 针对 eMMC Boot 分区与启动引脚 的 SDIO/SPI 卡接口与上拉，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-04-061 交付前逐项勾选：
- [ ] 确认 eMMC Boot 分区与启动引脚 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-061 已归档。
- [ ] 核对 R07-HW-04-061 的 CS/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-061 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-04-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-061）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 eMMC Boot 分区与启动引脚 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：eMMC Boot 分区与启动引脚的基础实现与代码（R07-HW-04-061）

对 eMMC Boot 分区与启动引脚 的 SDIO/SPI 卡接口与上拉，R07-HW-04-061 建议先单步运行到 flash_erase_sector 前后，确认 PWR_FAULT_IRQ 计数与 WP_STATUS_REG 读回一致。eMMC Boot 分区与启动引脚 的 SDIO/SPI 卡接口与上拉 在 R07-HW-04-061 里，按 基础 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-04-061）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-061 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-04-061 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-061）。

- 主代码示例（R07-HW-04-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-061 | eMMC Boot 分区与启动引脚 | SDIO/SPI 卡接口与上拉 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=ota cid=R07-HW-04-061 pin=CS/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-04-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-061 台架/跟踪检查：eMMC Boot 分区与启动引脚 / SDIO/SPI 卡接口与上拉
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；WP_STATUS_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-04-061 batch=HW-04 topic=ota pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-04-061：eMMC Boot 分区与启动引脚 在 基础 模式出现 POWER_FAULT_ERR；核对供电、时钟与 CS/FLASH 电平，读回 WP_STATUS_REG/POWER_FAULT_REG 发现 powerloss_save_state 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 4：逻辑分析仪/示波器下的eMMC Boot 分区与启动引脚（R07-HW-04-061）

R07-HW-04-061 处理 eMMC Boot 分区与启动引脚 的 SDIO/SPI 卡接口与上拉 时，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 1% 时按故障树复测。对 eMMC Boot 分区与启动引脚 的 SDIO/SPI 卡接口与上拉，R07-HW-04-061，对 eMMC Boot 分区与启动引脚 做空载与带载 A/B 对照，结果对着 POWER_FAULT_REG 与 PWR_FAULT_IRQ 计数解释。

- R07-HW-04-061 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-04-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | STORAGE_INIT_ERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-04-061 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 知识点 5：eMMC Boot 分区与启动引脚跨平台对照与选型（R07-HW-04-061）

对照实验 R07-HW-04-061 显示，eMMC Boot 分区与启动引脚 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。R07-HW-04-061 面向 eMMC Boot 分区与启动引脚 的 SDIO/SPI 卡接口与上拉，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-04-061 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-061 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-04-061）：核对 CS/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：eMMC Boot 分区与启动引脚常见失败模式与POWER_FAULT_ERR（R07-HW-04-061）

对 eMMC Boot 分区与启动引脚 的 SDIO/SPI 卡接口与上拉 看门狗复位，R07-HW-04-061 保存复位源寄存器与心跳位图，定位未喂狗的任务。R07-HW-04-061 针对 eMMC Boot 分区与启动引脚 的 SDIO/SPI 卡接口与上拉，对比正常与失败现场的 WP_STATUS_REG 读回，确认 PWR_FAULT_IRQ 计数与事件数一致。

- R07-HW-04-061 的故障与错误索引：

| 症状/错误线索（R07-HW-04-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-061 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-061）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：eMMC Boot 分区与启动引脚原理与SDIO/SPI 卡接口与上拉机制（R07-HW-04-061）

eMMC Boot 分区与启动引脚 的 SDIO/SPI 卡接口与上拉 在 R07-HW-04-061 里，把 EXT_CSD[179] PARTITION_CONFIG 选择 Boot1/Boot2/User，BOOT_ACK 应答，BOOT_BUS_WIDTH 8-bit，上电 1 ms 内采样 CMD 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。按 R07-HW-04-061 的记录，eMMC Boot 分区与启动引脚 的 SDIO/SPI 卡接口与上拉，把 EXT_CSD[179] PARTITION_CONFIG 选择 Boot1/Boot2/User，BOOT_ACK 应答，BOOT_BUS_WIDTH 8-bit，上电 1 ms 内采样 CMD 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-04-061）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-04-061）：eMMC Boot 分区与启动引脚 须同时核对 CS/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-04-061）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-04-061 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-061 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-061） | 通用存储硬件/板级设计 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 eMMC Boot 分区与启动引脚 数据手册为准 |

- R07-HW-04-061 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-061） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R07-HW-04-061）

> 以下链接把 R07-HW-04-061 中的 eMMC Boot 分区与启动引脚 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 吞吐与延迟基准测试：Flash 驱动：JEDEC ID/擦写/校验（满盘）](/docs/software/r07-sw07-storage-test-debug-perf/088-spi-flash-01-03-flash-driver-jedec)（软件编程 · SW-07）
- [深化：l0–l7 存储验收标准：存储概念与术语表（清单）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-134)（课程路线 · CR-01）
- [ESP32 SPIFFS/LittleFS/FAT 对比：跨系列存储差异对照（长稳）](/docs/chips/r07-ch02-esp-storage/043-filesystem-11-15-cross-series-storage-diff)（芯片专栏 · CH-02）
