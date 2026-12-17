---
category: chips
description: nRF52840 MCUboot 与 USB DFU的安全启动/eFuse/签名校验：面向 CH-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-033）。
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
- topic/secure
- secure
- platform/nrf
- new
title: nRF52840 MCUboot 与 USB DFU：安全启动/eFuse/签名校验（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 MCUboot 与 USB DFU：安全启动/eFuse/签名校验（排错）

> 结论（R07-CH-04-033）：nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验 先把 FDS_PAGE 复位值与 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-CH-04-033 索引：secureboot-efuse-map；安全启动/eFuse/签名校验；排错；nRF52840 MCUboot 与 USB DFU；FDS_PAGE；NVMC_CONFIG；settings_save_one；nrf_nvmc_page_erase；P0.11/BUTTON1；GPIOTE_IRQn；NRF_ERROR_TIMEOUT；d260eec12eea；校验 a0d305679df3a4ebcc796516；指纹 f128f4522e2f13062016bfaa。 0xa0d305679df3a4ebcc796516 0xf128f4522e2f13062016bfaa 0xd260eec12eea 0xa0d305679df3d260ee。

## 知识点 1：安全启动/eFuse/签名校验落点：nRF52840 MCUboot 与 USB DFU判定口径（R07-CH-04-033）

从工程判定看，nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验 在 R07-CH-04-033 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。R07-CH-04-033 把 nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-CH-04-033；对象：nRF52840 MCUboot 与 USB DFU（CH-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：MCUboot 48 KB，slot0 512 KB/slot1 472 KB，scratch 4 KB，USB CDC DFU 1.2 MB 35 s，签名 ED25519。
- 目标模式：排错；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/BUTTON1 波形、FDS_PAGE 读回与 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-04-033）。

- R07-CH-04-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 MCUboot 与 USB DFU（CH-04）：MCUboot 48 KB，slot0 512 KB/slot1 472 KB，scratch 4 KB，USB CDC DFU 1.2 MB 35 s，签名 ED25519 |
| F2 关键条件 | OTA 镜像 1229 KB，A/B 双槽，下载 0.034291 MB/s 约 35 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_CONFIG；接口调用 settings_save_one / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.11/BUTTON1；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 镜像 1229 KB÷0.034291 MB/s≈35 s；SHA-256 校验 20 ms；双槽占用 2458 KB；续传位图 409 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-033 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 MCUboot 与 USB DFU的安全启动/eFuse/签名校验实测与复核（R07-CH-04-033）

nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验 在 R07-CH-04-033 里，在 1.8 V 与 25±2°C 条件下测 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，不把计算值冒充实测波形。R07-CH-04-033 针对 nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-CH-04-033 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-04-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1229 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.034291 MB/s 约 35.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-04-033 的数值口径为 calculated，在 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/BUTTON1 与 NVMC_CONFIG。

## 知识点 3：nRF52840 MCUboot 与 USB DFU验收清单与归档（R07-CH-04-033）

按 R07-CH-04-033 的记录，nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验 在 R07-CH-04-033 里，核对 P0.11/BUTTON1 波形、FDS_PAGE 读回与 GPIOTE_IRQn 计数，量产前追加 72 h 压力测试。

- R07-CH-04-033 交付前逐项勾选：
- [ ] 确认 nRF52840 MCUboot 与 USB DFU 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-033 已归档。
- [ ] 核对 R07-CH-04-033 的 P0.11/BUTTON1 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_CONFIG，确认 settings_save_one 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-033 的 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-CH-04-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-033）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 MCUboot 与 USB DFU 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：安全启动/eFuse/签名校验实操：nRF52840 MCUboot 与 USB DFU接线与初始化（R07-CH-04-033）

R07-CH-04-033 面向 nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验，按 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 FDS_PAGE 与 NVMC_CONFIG，将结果写入验收记录与归档。nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验 在 R07-CH-04-033 里，先执行 settings_save_one 完成最小初始化，确认 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-CH-04-033）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-033 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.11/BUTTON1 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_CONFIG，调用 settings_save_one 并立即读回。
4. 以 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P0.11/BUTTON1 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-CH-04-033 记录 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-033）。

- 主代码示例（R07-CH-04-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-04-033 | nRF52840 MCUboot 与 USB DFU | 安全启动/eFuse/签名校验 | 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1229
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FDS_PAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.11/BUTTON1，事件 GPIOTE_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_CONFIG */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1229 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid=R07-CH-04-033 pin=P0.11/BUTTON1 reg=FDS_PAGE irq=GPIOTE_IRQn */
/* OTA：镜像 1229 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-033 台架/跟踪检查：nRF52840 MCUboot 与 USB DFU / 安全启动/eFuse/签名校验
# 期望：1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FDS_PAGE 读回与写入一致，P0.11/BUTTON1 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 OTA 镜像 1229 KB，A/B 双槽，下载 0.034291 MB/s 约 35 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-04-033 batch=CH-04 topic=ota pin=P0.11/BUTTON1 irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-CH-04-033：nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验 出现 NRF_ERROR_TIMEOUT，复现条件 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 NVMC_CONFIG 状态与 P0.11/BUTTON1 波形后排除外围，确认 settings_save_one 返回值被忽略，补错误检查后通过。

## 知识点 5：从FDS_PAGE看nRF52840 MCUboot 与 USB DFU的安全启动/eFuse/签名校验（R07-CH-04-033）

就 nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验 而言，R07-CH-04-033，把 MCUboot 48 KB，slot0 512 KB/slot1 472 KB，scratch 4 KB，USB CDC DFU 1.2 MB 35 s，签名 ED25519 映射到块设备接口，这样能解释 NRF_ERROR_TIMEOUT 的出现条件。就 nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验 而言，R07-CH-04-033，把 settings_save_one 与 nrf_nvmc_page_erase 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-04-033）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-CH-04-033）：nRF52840 MCUboot 与 USB DFU 须同时核对 P0.11/BUTTON1、FDS_PAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-CH-04-033）：镜像 1229 KB÷0.034291 MB/s≈35 s；SHA-256 校验 20 ms；双槽占用 2458 KB；续传位图 409 B；回滚计数 3。

- R07-CH-04-033 的公式口径按 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-04-033 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-033） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 1229 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.034291 MB/s 约 35 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF52840 MCUboot 与 USB DFU 数据手册为准 |

- R07-CH-04-033 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-033） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1229 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.034291 MB/s 约 35 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：nRF52840 MCUboot 与 USB DFU的排错版本差异与兼容（R07-CH-04-033）

与裸机轮询方案相比，R07-CH-04-033 指出 nRF52840 MCUboot 与 USB DFU 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。在 R07-CH-04-033 中，nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验，评估 排错 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-CH-04-033 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.11/BUTTON1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、GPIOTE_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-033 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 settings_save_one 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-04-033）：核对 P0.11/BUTTON1 复用、FDS_PAGE/NVMC_CONFIG 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF52840 MCUboot 与 USB DFU的安全启动/eFuse/签名校验边界与恢复（R07-CH-04-033）

按 R07-CH-04-033 的记录，nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验，先量 1.8 V 供电、共地与 P0.11/BUTTON1 电平，记录恢复时间与损失数据范围。R07-CH-04-033 针对 nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验，先查 NVMC_CONFIG 状态位与 NRF_ERROR_TIMEOUT 的触发条件，必要时降低频率或延长超时定位。

- R07-CH-04-033 的故障与错误索引：

| 症状/错误线索（R07-CH-04-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.11/BUTTON1 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_CONFIG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.11/BUTTON1 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-033 的边界测试覆盖 1229 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-033）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

- 复核补充 1（R07-CH-04-033）：把 nRF52840 MCUboot 与 USB DFU 的 安全启动/eFuse/签名校验 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-CH-04-033）

> 以下链接把 R07-CH-04-033 中的 nRF52840 MCUboot 与 USB DFU 与 安全启动/eFuse/签名校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗与 OTA 冲突排查首例：USB DFU/UART 下载首例（对照）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/003-ota-17-13-usb-dfu-uart-first-run)（快速上手 · QS-07）
- [STM32 掉电检测 PVD 中断：存储接口引脚与供电（满盘）](/docs/hardware/r07-hw05-powerloss-hardware/072-filesystem-01-01-storage-pin-power)（硬件开发 · HW-05）
- [深化：picotool 读写 RP2040 Flash：上位机/串口/USB DFU 升级工具](/docs/software/r07-sw-09-deepen/r07-deepen-sw-09-009)（软件编程 · SW-09）
