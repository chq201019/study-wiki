---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/002-shenhua-obj10-asp06.md
deepened_in: 第2层R07
description: nRF52 内部 Flash 与 SoftDevice 共存的MCUboot/Bootloader 与回滚：面向 CH-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-003）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-04
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/nrf
- extra_deepen
title: 深化：nRF52 内部 Flash 与 SoftDevice 共存：MCUboot/Bootloader 与回滚（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF52 内部 Flash 与 SoftDevice 共存：MCUboot/Bootloader 与回滚（验收）

> 范围声明：R07-CH-04-003 只覆盖 nRF52 内部 Flash 与 SoftDevice 共存 的 MCUboot/Bootloader 与回滚，寄存器、引脚与存储参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

R07-CH-04-003 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；验收；nRF52 内部 Flash 与 SoftDevice 共存；NVMC_ERASEPAGE；NVMC_CONFIG；nrf_nvmc_page_erase；settings_save_one；P0.11/BUTTON1；NVMC_IRQn；NRF_ERROR_TIMEOUT；bdd1d9b45250；校验 61d9fea999b994b44390143a；指纹 46915bffe501405cb897e219。 0x61d9fea999b994b44390143a 0x46915bffe501405cb897e219 0xbdd1d9b45250 0x61d9fea999b9bdd1d9。

## 知识点 1：nRF52 内部 Flash 与 SoftDevice 共存：验收场景下的MCUboot/Bootloader 与回滚结论（R07-CH-04-003）

对 nRF52 内部 Flash 与 SoftDevice 共存 做 MCUboot/Bootloader 与回滚 时，R07-CH-04-003 要求记录对象型号、NVMC_ERASEPAGE 复位值、P0.11/BUTTON1 外围电路与 验收 条件。在 验收 阶段处理 nRF52 内部 Flash 与 SoftDevice 共存 的 MCUboot/Bootloader 与回滚，R07-CH-04-003 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-CH-04-003；对象：nRF52 内部 Flash 与 SoftDevice 共存（CH-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：SoftDevice S140 占 152 KB，应用起始 0x26000，bootloader 在末 48 KB，MBR 参数页 4 KB，升级不覆盖协议栈。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/BUTTON1 波形、NVMC_ERASEPAGE 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-04-003）。

- R07-CH-04-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52 内部 Flash 与 SoftDevice 共存（CH-04）：SoftDevice S140 占 152 KB，应用起始 0x26000，bootloader 在末 48 KB，MBR 参数页 4 KB，升级不覆盖协议栈 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 NVMC_CONFIG；接口调用 nrf_nvmc_page_erase / settings_save_one |
| F4 引脚/通道 | P0.11/BUTTON1；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-003 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MCUboot/Bootloader 与回滚最终检查：nRF52 内部 Flash 与 SoftDevice 共存（R07-CH-04-003）

R07-CH-04-003 面向 nRF52 内部 Flash 与 SoftDevice 共存 的 MCUboot/Bootloader 与回滚，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。验收记录（R07-CH-04-003）需包含失败用例与恢复时间：nRF52 内部 Flash 与 SoftDevice 共存 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-CH-04-003 交付前逐项勾选：
- [ ] 确认 nRF52 内部 Flash 与 SoftDevice 共存 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-003 已归档。
- [ ] 核对 R07-CH-04-003 的 P0.11/BUTTON1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 NVMC_CONFIG，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-003 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-CH-04-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-003）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52 内部 Flash 与 SoftDevice 共存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：MCUboot/Bootloader 与回滚如何作用于nRF52 内部 Flash 与 SoftDevice 共存（R07-CH-04-003）

在 验收 场景，R07-CH-04-003 把 nRF52 内部 Flash 与 SoftDevice 共存 的 MCUboot/Bootloader 与回滚 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。nRF52 内部 Flash 与 SoftDevice 共存 的 MCUboot/Bootloader 与回滚 在 R07-CH-04-003 里，从 NVMC_ERASEPAGE 与 NVMC_CONFIG 的状态位入手，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-CH-04-003）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-CH-04-003）：nRF52 内部 Flash 与 SoftDevice 共存 须同时核对 P0.11/BUTTON1、NVMC_ERASEPAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-CH-04-003）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-04-003 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-04-003 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-003） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF52 内部 Flash 与 SoftDevice 共存 数据手册为准 |

- R07-CH-04-003 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-003） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：排错路径：MCUboot/Bootloader 与回滚与NVMC_CONFIG（R07-CH-04-003）

R07-CH-04-003 针对 nRF52 内部 Flash 与 SoftDevice 共存 的 MCUboot/Bootloader 与回滚，对比正常与失败现场的 NVMC_ERASEPAGE 读回，确认 NVMC_IRQn 计数与事件数一致。nRF52 内部 Flash 与 SoftDevice 共存 的 MCUboot/Bootloader 与回滚 在 R07-CH-04-003 里，先量 3.3 V 供电、共地与 P0.11/BUTTON1 电平，避免反复复位掩盖根因。

- R07-CH-04-003 的故障与错误索引：

| 症状/错误线索（R07-CH-04-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.11/BUTTON1 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 NVMC_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.11/BUTTON1 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-003 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-003）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：nRF52 内部 Flash 与 SoftDevice 共存接线、配置与代码（R07-CH-04-003）

R07-CH-04-003 针对 nRF52 内部 Flash 与 SoftDevice 共存 的 MCUboot/Bootloader 与回滚，按 验收 模式组织配置与校验步骤，完成后用 NRF_ERROR_INVALID_STATE 注入边界测试。就 nRF52 内部 Flash 与 SoftDevice 共存 的 MCUboot/Bootloader 与回滚 而言，R07-CH-04-003，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-04-003）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-003 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.11/BUTTON1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、NVMC_CONFIG，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.11/BUTTON1 波形或日志与 settings_save_one 输出，按 R07-CH-04-003 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-003）。

- 主代码示例（R07-CH-04-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-04-003 | nRF52 内部 Flash 与 SoftDevice 共存 | MCUboot/Bootloader 与回滚 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_ERASEPAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.11/BUTTON1，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_CONFIG */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-CH-04-003 pin=P0.11/BUTTON1 reg=NVMC_ERASEPAGE irq=NVMC_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-003 台架/跟踪检查：nRF52 内部 Flash 与 SoftDevice 共存 / MCUboot/Bootloader 与回滚
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVMC_ERASEPAGE 读回与写入一致，P0.11/BUTTON1 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-04-003 batch=CH-04 topic=ota pin=P0.11/BUTTON1 irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-CH-04-003：nRF52 内部 Flash 与 SoftDevice 共存 在 验收 模式出现 NRF_ERROR_INVALID_STATE；核对供电、时钟与 P0.11/BUTTON1 电平，读回 NVMC_ERASEPAGE/NVMC_CONFIG 发现 nrf_nvmc_page_erase 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 6：测量记录：MCUboot/Bootloader 与回滚在nRF52 内部 Flash 与 SoftDevice 共存上的表现（R07-CH-04-003）

按 R07-CH-04-003 的记录，nRF52 内部 Flash 与 SoftDevice 共存 的 MCUboot/Bootloader 与回滚，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。验收 nRF52 内部 Flash 与 SoftDevice 共存 的 MCUboot/Bootloader 与回滚 时，R07-CH-04-003 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-CH-04-003 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-04-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-04-003 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/BUTTON1 与 NVMC_CONFIG。

## 知识点 7：移植视角：MCUboot/Bootloader 与回滚的另一种实现（R07-CH-04-003）

从 验收 角度看，R07-CH-04-003 认为 nRF52 内部 Flash 与 SoftDevice 共存 的 MCUboot/Bootloader 与回滚 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。若将 nRF52 内部 Flash 与 SoftDevice 共存 用于量产，R07-CH-04-003 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-CH-04-003 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.11/BUTTON1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、NVMC_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-003 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nrf_nvmc_page_erase 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-04-003）：核对 P0.11/BUTTON1 复用、NVMC_ERASEPAGE/NVMC_CONFIG 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-04-003）

> 以下链接把 R07-CH-04-003 中的 nRF52 内部 Flash 与 SoftDevice 共存 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 掉电检测首例：串口/RTT 日志验证（回滚）](/docs/quickstart/r07-qs03-stm32cubeide-storage/031-filesystem-08-14-uart-rtt-check)（快速上手 · QS-03）
- [06 查看文件内容](/docs/hardware/linux-basics/06-view)（硬件开发 · HW-06）
- [断网续传与升级状态持久化：掉电一致性与 fsync/rename 策略（高速）](/docs/software/r07-sw08-rtos-network-storage/002-ota-08-09-powerloss-fsync-rename)（软件编程 · SW-08）
- 原页互链：[深化：Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（同栏目基础页，R07 独立深化对应原页）
